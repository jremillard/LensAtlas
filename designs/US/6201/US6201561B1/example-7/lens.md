# Laser scanning lens with one element for a slanted beam, 332.3 mm

- lens: US6201561B1/example-7
- source: US6201561B1
- example: Seventh embodiment, paragraph 84 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, tilted and decentered, mirror, anamorphic asphere
- materials: refractive index
- configurations: 4
- object: infinity
- focal_length_mm: 332.3
- half_field_deg: 25.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens with a single element for laser printers, by Fuji Xerox. The beam meets the turning
mirror at a slant, so that it can come in through the space above or below the lens. The two faces
are shaped so that the scan line stays straight and sharp all the same, and one lens can serve
several beams at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- y runs along the scan line, x across it.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵, with cx and cy one over the radii. The patent has this equation only as a
  picture; this common form gives the printed radii along the lens and a sharp straight scan line.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at the wavelength of the laser, which the patent does not name.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption; the indices are given for the
  laser.
- Image: surface 8, plane.

| position | a | b |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -5 | 5 |
| 3 | -10 | 10 |
| 4 | -12.8 | 12.8 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 100 | air | stop, start plane in the incoming beam |
| 2 | coordinate break |  | -17 |  | to the axis of the lens and the center of the polygon |
| 3 | coordinate break |  | 17 |  | the polygon turns |
| 4 | sphere | infinity | -17 | mirror | face of the polygon |
| 5 | coordinate break |  | 160.559 |  | back to the axis of the lens |
| 6 | anamorphic asphere | y: 1191.53, x: 2680000 | 22.479 | 1.588546 |  |
| 7 | anamorphic asphere | y: -232.672, x: -62.8226 | 329.157 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 1630000000 | 47.1969 | -6.54434E-09 | 1.55993E-12 | -1.70743E-16 | -1.43255E-23 | 0.00623889 | -1.11294 | -0.483685 | -2.70993 |
| 7 | -0.895159 | -1.8717 | -1.60633E-09 | 6.64881E-17 | 6.96807E-16 | -5.73494E-20 | 1.82238 | -11.1481 | -0.70045 | -0.565437 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 184 | 0 | decenter first |
| 3 | 0 | 0 | a | 0 | 0 | decenter first |
| 5 | 0 | 0 | b | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 332.3 | mm | 1.99 | printed | text.md, paragraphs 60 and 81: focal length in the fast scan direction |
| h | height y of the light point on the drum | position 4 | 148.5 | mm | 0.6 | printed | half of the scanning width, 297 mm, in text.md |
| bow | largest difference of the places x of the light point on the drum | positions 1 to 4 | 0.01 | mm | 0.01 | printed | curvature of the scan line (BOW), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table follows the beam from the start plane over the turning mirror (polygon) to the drum. The
  beam comes in at 4 degrees to the plane of the scan, on the side of negative x; the column a is
  the turn of the polygon in degrees and b the turn back. The start plane is a choice.
- The center of the polygon is 17 mm behind the face, on the line of the incoming beam (text). It is
  taken at the height of the point where the beam meets the face.
- Across the scan line the light comes from a line focus on the mirror, not from infinity. A
  cylinder lens of 103 mm focal length makes it; it is not in the table.
- BP of the first face is printed "01.11294". It is taken as -1.11294: the light then stays within
  0.8 mm of its focus over the whole line, with a straight line and the printed width. With a plus
  sign it does not.
- The same lens is also meant for a beam at 8 degrees.
- Check: over the whole line the light point stays on a line that is straight within 0.002 mm.
- Field: the patent prints an angle of view of ±25.6 degrees, ±12.8 degrees at the polygon.
- The table was read by an AI from the text of the patent and traced before it was taken.
