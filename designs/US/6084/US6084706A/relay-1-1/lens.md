# Mirror relay 1:1 of a laser pattern writer, with tilted mirrors

- lens: US6084706A/relay-1-1
- source: US6084706A
- example: Code V listing "1:1 Reduction Afocal Relay" in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, mirror
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.04
- wavelength_um: 0.3514
- reading: AI

## Description

A relay by Etec Systems that copies the row of laser spots in a machine that writes masks for
computer chips, at the same size. After a weak field lens the light meets a concave, a convex and a
concave mirror, much like an Offner relay; the mirrors are tilted a little so that the light passes
beside them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are at 351.4 nm, the reference color of the listing.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at a distance of 12.7017 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.04.
- Field: object heights up to 38.1.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -184.0992 | 8.0298544 | 1.476662 | field lens, fused silica |
| 2 | sphere | -181.2036 | 0 | air |  |
| 3 | coordinate break |  | 288.667317 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | -294.64 | 0.0001524 | mirror | concave mirror RM1 |
| 6 | coordinate break |  | -145.546673 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -147.6629 | 0 | mirror | convex mirror RM2, stop |
| 9 | coordinate break |  | 147.959673 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -294.64 | 0 | mirror | concave mirror RM3 |
| 12 | coordinate break |  | 0 |  |  |
| 13 | coordinate break |  | -282.845485 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are refractive indices.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -37.33754 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 36.73678 | 0 | 0 | 5.604311 | 0 | decenter first |
| 6 | 0 | 0 | 0 | 5.604311 | 0 | decenter first |
| 7 | 0.3659886 | 0 | 0 | -11.134474 | 0 | decenter first |
| 9 | 0 | 0 | 0 | -11.134474 | 0 | decenter first |
| 10 | 0.364236 | 0 | 0 | 5.757138 | 0 | decenter first |
| 12 | 0 | 0 | 0 | 5.757138 | 0 | decenter first |
| 13 | -3.128721 | 0 | 0 | -0.501616 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | height of the image over height of the object | object points along y, up to 38.1 mm | -1 |  | 0.002 | printed | title of the listing, "1:1" |
| spot | full width of the light of one object point in the image plane | numerical aperture 0.04, object heights 0 to 38.1 mm along y | 0 | mm | 0.008 | printed | the image lies at the printed distance, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The listing is in inches. All lengths here are multiplied by 25.4. Flat dummy surfaces are left
  out and their distances added.
- The machine works with 351.1, 351.4 and 363.8 nm; at 363.8 nm fused silica has the index 1.474723.
- Corrected misprint: the text prints the radius of the first face as "-724800". The trace asks for
  -7.24800 inch: with it the light of each point lands within 8 um and the size is 1:1 within
  0.0003; with a flat face the light spreads over 100 um and the size is 2.8 % off. The listing
  proves it too: "EFL 1514.9226", "RED 0.9984" and "FNO 12.4804" (inches) follow as 1514.87, 0.9984
  and 12.4804 with -7.24800; with a flat face the focal length would be 15.0.
- The row of spots is along y, from -38.1 to 38.1 mm. The listing names points at 0, 25.4 and 38.1
  mm.
- Code V counts tilts about y the other way than this file: its BDE has the opposite sign here.
- The three flat mirrors that fold the light (between the lens and RM1, and behind RM3) do not
  change the image and are not in the listing as mirrors.
- The table was read by an AI from the text of the patent and traced before it was taken.
