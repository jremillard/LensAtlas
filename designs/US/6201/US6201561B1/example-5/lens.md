# Laser scanning lens with one element for a slanted beam, 172 mm

- lens: US6201561B1/example-5
- source: US6201561B1
- example: Example 5, Table 1 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, tilted and decentered, mirror, anamorphic asphere
- materials: refractive index
- configurations: 4
- object: infinity
- half_field_deg: 35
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
- Entrance pupil diameter 4. A slit cuts the beam to 2.4 in y.
- Field: not given in the lens table. See the notes. See the positions.
- Wavelengths: 0.78 um. The main one is 0.78 um. It is an assumption; the indices are given for the
  laser.
- Image: surface 8, plane.

| position | a | b |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -5 | 5 |
| 3 | -10 | 10 |
| 4 | -17.5 | 17.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 100 | air | stop, start plane in the incoming beam |
| 2 | coordinate break |  | -17 |  | to the axis of the lens and the center of the polygon |
| 3 | coordinate break |  | 17 |  | the polygon turns |
| 4 | sphere | infinity | -17 | mirror | face of the polygon |
| 5 | coordinate break |  | 80.8626 |  | back to the axis of the lens |
| 6 | anamorphic asphere | y: 703.448, x: -189904 | 18.8919 | 1.608924 |  |
| 7 | anamorphic asphere | y: -120.549, x: -31.778 | 170.9 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | -7739049 | -106.304 | -1.114101E-07 | 1.26205E-10 | -3.466258E-14 | 3.780015E-18 | 0.172547 | -0.156706 | -0.181259 | -0.266155 |
| 7 | -0.919249 | -1.05514 | -1.160077E-08 | 3.249415E-13 | 4.730367E-14 | -9.475326E-18 | 2.46577 | 1.53404 | -0.319468 | -0.23361 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 188 | 0 | decenter first |
| 3 | 0 | 0 | a | 0 | 0 | decenter first |
| 5 | 0 | 0 | b | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | position 4 | 105 | mm | 0.6 | printed | half of the scanning width, 210 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table follows the beam from the start plane over the turning mirror (polygon) to the drum. The
  beam comes in at 8 degrees to the plane of the scan, on the side of negative x; the column a is
  the turn of the polygon in degrees and b the turn back. The start plane is a choice.
- The center of the polygon is 17 mm behind the face, on the line of the incoming beam (text). It is
  taken at the height of the point where the beam meets the face.
- Across the scan line the light comes from a line focus on the mirror, not from infinity. A
  cylinder lens of 50 mm focal length makes it; it is not in the table.
- D3 is printed 18.8919, the number of D2 once more. It is taken as 170.9 by calculation. With it
  the light point travels 172.03 mm for each radian within 0.09 mm over the whole line, as printed,
  and the focus across the line lies where it does in the other examples. The other numbers of the
  example are proven by the printed radii along the lens (Tables 2, 3, 5 and 6).
- The index is printed 1.608927 in Table 1 and 1.608924 in Tables 2, 3, 5 and 6 and in the other
  examples; 1.608924 is taken.
- The patent gives 172.02847 mm as focal length. That is the travel of the light point for each
  radian; for a parallel beam near the axis the focal length is 170.5 mm.
- Check: over the whole line the light point stays on a line that is straight within 0.240 mm. With
  a parallel beam the focus along the line is about 2.4 mm in front of the drum, in the other
  examples about 8 mm; the real beam may not be quite parallel. Across the line it is within 3 mm of
  the drum.
- Field: the patent prints an angle of view of ±35 degrees, ±17.5 degrees at the polygon.
- The table was read by an AI from the text of the patent and traced before it was taken.
