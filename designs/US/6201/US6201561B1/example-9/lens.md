# Laser scanning lens with one element for a slanted beam, 172 mm, shifted faces

- lens: US6201561B1/example-9
- source: US6201561B1
- example: Example 9, Table 11 in text.md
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
- Image: surface 11, plane.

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
| 5 | coordinate break |  | 80.0072 |  | back to the axis of the lens |
| 6 | coordinate break |  | 0 |  | shift of the first face |
| 7 | anamorphic asphere | y: 801.102, x: -72136 | 17.9415 | 1.608924 |  |
| 8 | coordinate break |  | 0 |  | shift of the second face against the first |
| 9 | anamorphic asphere | y: -115.607, x: -31.985 | 173.34 | air |  |
| 10 | coordinate break |  | 0 |  | back to the axis |
| 11 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 2058859 | 78.1025 | -8.997268E-08 | 1.195005E-10 | -3.871579E-14 | 5.175971E-18 | 0.296454 | -0.177309 | -0.170359 | -0.276339 |
| 9 | -0.796951 | -1.69896 | -1.814191E-08 | 1.012424E-10 | 4.264126E-14 | -1.004636E-17 | 1.84297 | -0.862436 | -0.282509 | -0.184598 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 186 | 0 | decenter first |
| 3 | 0 | 0 | a | 0 | 0 | decenter first |
| 5 | 0 | 0 | b | 0 | 0 | decenter first |
| 6 | -1.415185 | 0 | 0 | 0 | 0 | decenter first |
| 8 | 0.543834 | 0 | 0 | 0 | 0 | decenter first |
| 10 | 0.871351 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | position 4 | 105 | mm | 0.6 | printed | half of the scanning width, 210 mm, in text.md |
| bow | largest difference of the places x of the light point on the drum | positions 1 to 4 | 0.001 | mm | 0.003 | printed | curvature of the scan line (BOW), in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table follows the beam from the start plane over the turning mirror (polygon) to the drum. The
  beam comes in at 6 degrees to the plane of the scan, on the side of negative x; the column a is
  the turn of the polygon in degrees and b the turn back. The start plane is a choice.
- The center of the polygon is 17 mm behind the face, on the line of the incoming beam (text). It is
  taken at the height of the point where the beam meets the face.
- Across the scan line the light comes from a line focus on the mirror, not from infinity. A
  cylinder lens of 50 mm focal length makes it; it is not in the table.
- DP of the first face is printed "2.763390E-01". It is taken as negative, as in all other examples:
  with the plus sign the focus runs away by more than 100 mm at the end of the line.
- The faces are shifted towards the side of the incoming beam (h1 and h2 in Table 11, 1.415185 and
  0.871351 mm). The scan line then is straight within 0.002 mm, printed 0.001.
- The patent gives 172.02847 mm as focal length. That is the travel of the light point for each
  radian; for a parallel beam near the axis the focal length is 167.1 mm.
- Check: over the whole line the light point stays on a line that is straight within 0.002 mm. With
  a parallel beam the focus along the line is about 8 mm in front of the drum in the examples of
  this patent; the real beam may not be quite parallel. Across the line it is within 3 mm of the
  drum, here 6 mm.
- Field: the patent prints an angle of view of ±35 degrees, ±17.5 degrees at the polygon.
- The table was read by an AI from the text of the patent and traced before it was taken.
