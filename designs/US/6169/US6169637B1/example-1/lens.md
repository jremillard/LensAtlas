# Mirror lens in one cemented block, f = 41.8 mm, for an electronic camera, example 1

- lens: US6169637B1/example-1
- source: US6169637B1
- example: Working Example 1
- type: telephoto
- elements: 1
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
back, returns to a small mirror on the front, and leaves through the middle of the back. The whole
lens is one single piece of glass, made for one color. The light meets the sensor almost at right
angles over the whole picture. By Nikon, from the patent "Catadioptric lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the lens table.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -23.81093 | 15.08675 | 1.5168 | L_1, light comes in through the outer ring |
| 2 | sphere | -37.21891 | -15.08675 | mirror | L_1, ring-shaped main mirror |
| 3 | sphere | -23.81093 | 15.08675 | mirror | L_1, small second mirror |
| 4 | sphere | -37.21891 | 10.09192 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are the index alone. The patent prints no Abbe number for this example.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | d line | 41.8 | mm | 0.167 | printed | text |
| A_f | distance between the two mirrors along the axis, divided by the focal length | from the table | 0.361 |  | 0.002 | printed | TABLE 1, condition (5) |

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
