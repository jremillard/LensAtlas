# Camera lens, 4 elements, 4.45 mm, f/2

- lens: US8508862B2/example-1
- source: US8508862B2
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 4.45 mm at f/2, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.1813 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 5.5902 | 6.271 | air |  |
| 3 | 6.6214 | 3 | 1.69098 / 53 | element 2, asphere |
| 4 | -4.6569 | 0.704 | air | asphere |
| 5 | infinity | 0.482 | air | stop |
| 6 | -19.6807 | 0.701 | 1.614 / 25.5 | element 3, asphere |
| 7 | 2.1692 | 0.4 | air | asphere |
| 8 | 2.8066 | 2 | 1.53391 / 56 | element 4, asphere |
| 9 | -10.0261 | 4.088 | air | asphere |
| 10 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.2372852363 | -1.563829503E-03 | 3.306908776E-04 | 4.775687503E-05 | -8.46365005E-05 | -2.470406364E-04 | 1.768512451E-04 | -4.650552882E-05 |
| 4 | -9.459570665 | -7.271304498E-04 | -1.577353603E-04 | 6.019356252E-05 | -1.140324157E-04 | -3.929747709E-04 | 4.09514392E-04 | -1.388244978E-04 |
| 6 | 9.82509304 | 5.194942803E-03 | 7.125711249E-03 | -2.679007219E-03 | -2.504929729E-03 | 8.995574922E-04 | 8.431652383E-04 | -1.946755346E-04 |
| 7 | -3.353135326 | 2.793732674E-03 | -3.362440363E-03 | -4.412792343E-04 | 5.948450816E-05 | -2.173695839E-03 | -5.497531937E-04 | 2.880556679E-03 |
| 8 | -5.839799381 | 3.57898007E-03 | 4.725725769E-04 | 5.274918238E-03 | 3.327238916E-04 | -4.37300283E-03 | -3.729281898E-03 | 5.690804746E-03 |
| 9 | -17.30677901 | 1.553762875E-03 | 8.034712604E-04 | -1.928875144E-03 | 4.028464452E-03 | 4.827012816E-04 | -4.477605276E-03 | 2.837369754E-03 |

| surface | A10 |
|---|---|
| 3 | 5.049345263E-06 |
| 4 | 1.720315122E-05 |
| 6 | -4.059294027E-05 |
| 7 | -9.375716025E-04 |
| 8 | -1.527172931E-03 |
| 9 | -5.276891998E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Example 1 in text.md |
| f_1 | focal length of element 1 |  | -7.25 | mm | 0.006 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent says that each lens has an F-number of about 2.0; the table has none.
- Field: a total angle of about 60 degrees is told for all lenses together, not next to the table.
