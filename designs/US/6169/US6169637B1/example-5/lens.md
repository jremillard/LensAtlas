# Mirror lens in one cemented block, f = 25.08 mm, for an electronic camera, example 5

- lens: US6169637B1/example-5
- source: US6169637B1
- example: Working Example 5
- type: telephoto
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.08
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
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -17.1 | 3.04 | 1.49782 / 82.5 | L_92, light comes in through the outer ring |
| 2 | sphere | 80 | 3.04 | 1.51454 / 54.5 | L_93 |
| 3 | sphere | -25.4021 | -3.04 | mirror | L_93, ring-shaped main mirror |
| 4 | sphere | 80 | -3.04 | 1.49782 / 82.5 | L_92 |
| 5 | sphere | -17.1 | -1.33 | 1.5168 / 64.1 | L_91 |
| 6 | sphere | -23.26681 | 1.33 | mirror | L_91, small second mirror |
| 7 | sphere | -17.1 | 3.04 | 1.49782 / 82.5 | L_92 |
| 8 | sphere | 80 | 3.04 | 1.51454 / 54.5 | L_93 |
| 9 | sphere | -25.4021 | 1.2 | 1.80518 / 25.3 | L_94 |
| 10 | sphere | 20 | 1.2 | 1.80411 / 46.5 | L_95 |
| 11 | sphere | -124.32407 | 0.5 | air |  |
| 12 | sphere | 100 | 1.2 | 1.76684 / 46.8 | L_96 |
| 13 | sphere | -126.87404 | 0.5 | air |  |
| 14 | sphere | 102.38223 | 1.2 | 1.76684 / 46.8 | L_97 |
| 15 | sphere | -44.80719 | 9.30115 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | d line | 25.08 | mm | 0.1 | printed | text |
| A_f | distance between the two mirrors along the axis, divided by the focal length | from the table | 0.295 |  | 0.002 | printed | TABLE 5, condition (5) |

## Printed but not compared

- Angle of the light at the edge of the picture, condition (2): the text does not define the middle
  of the ring exactly.
- F-number, image height and the curves of the aberrations: only in figures.

## Notes

- The small mirror covers the middle, so only light in the outer ring gets through. The table does
  not print the diameters of the ring and of the mirrors.
- The text says that the half field of the seven examples lies between 4.94 and 8.24 degrees. For an
  image height of 3.6 mm this fits: 8.24 degrees for the focal length 25.08 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
