# Mirror lens in one cemented block, f = 41.8 mm, for an electronic camera, example 6

- lens: US6169637B1/example-6
- source: US6169637B1
- example: Working Example 6
- type: telephoto
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.8
- wavelength_um: 0.58756
- reading: AI

## Description

A mirror lens (catadioptric lens) for a camera with a small sensor. The light enters through the
outer ring of a front face that bends inwards, runs through the glass to a ring-shaped mirror on the
back, returns to a small mirror on the front, and leaves through the middle of the back. The lenses
are cemented to one block, and a few small lenses behind it take away the colors. The light meets
the sensor almost at right angles over the whole picture. By Nikon, from the patent "Catadioptric
lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the lens table.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -23 | 6.2 | 1.49782 / 82.5 | L_112, light comes in through the outer ring |
| 2 | sphere | 40 | 6.2 | 1.5168 / 64.1 | L_113 |
| 3 | sphere | -38.81515 | -6.2 | mirror | L_113, ring-shaped main mirror |
| 4 | sphere | 40 | -6.2 | 1.49782 / 82.5 | L_112 |
| 5 | sphere | -23 | -1.5 | 1.5168 / 64.1 | L_111 |
| 6 | sphere | -31.18527 | 1.5 | mirror | L_111, small second mirror |
| 7 | sphere | -23 | 6.2 | 1.49782 / 82.5 | L_112 |
| 8 | sphere | 40 | 6.2 | 1.5168 / 64.1 | L_113 |
| 9 | sphere | -38.81515 | 1.5 | 1.7552 / 27.6 | L_114 |
| 10 | sphere | 25 | 1.5 | 1.74443 / 49.5 | L_115 |
| 11 | sphere | -48.71002 | 12.10988 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | d line | 41.8 | mm | 0.167 | printed | text |
| A_f | distance between the two mirrors along the axis, divided by the focal length | from the table | 0.333 |  | 0.002 | printed | TABLE 6, condition (5) |

## Printed but not compared

- Angle of the light at the edge of the picture, condition (2): the text does not define the middle
  of the ring exactly.
- F-number, image height and the curves of the aberrations: only in figures.

## Notes

- The small mirror covers the middle, so only light in the outer ring gets through. The table does
  not print the diameters of the ring and of the mirrors.
- The text says that the half field of the seven examples lies between 4.94 and 8.24 degrees. For an
  image height of 3.6 mm this fits: 4.94 degrees for the focal length 41.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
