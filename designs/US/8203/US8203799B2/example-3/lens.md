# Zoom lens, 8 elements, 5.98 to 17.298 mm, f/2.96 to 5.97

- lens: US8203799B2/example-3
- source: US8203799B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 17.298
- f_number: 2.96 to 5.97
- half_field_deg: 34.8 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 8 elements and 8 aspheric surfaces.
The focal length is 5.98 to 17.298 mm at f/2.96 to 5.97, with a half field of 34.8 to 12.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.98001 | 2.9633 | 34.8 | 8.47397 | 0.80166 | 5.38367 |
| 2 | 10.16983 | 4.2336 | 20.5 | 4.20275 | 7.59953 | 3.00315 |
| 3 | 17.29834 | 5.97 | 12.4 | 0.38726 | 13.53954 | 1.19075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.3125 | 0.8 | 1.53071 / 55.69 | element 1, asphere |
| 2 | -81.6191 | 0.8 | 1.63387 / 23.38 | element 2, asphere |
| 3 | -13.3905 | 0.8 | 1.53071 / 55.69 | element 3 |
| 4 | 39.3694 | d4 | air | asphere |
| 5 | 2.5006 | 1.1 | 1.53071 / 55.69 | element 4, asphere |
| 6 | 4.5492 | 0.15 | 1.63387 / 23.38 | element 5 |
| 7 | 2.5784 | 0.7 | air | asphere |
| 8 | infinity | 0.1 | air | stop |
| 9 | 4.9712 | 1 | 1.53071 / 55.69 | element 6, asphere |
| 10 | 102.653 | d10 | air |  |
| 11 | -8.5328 | 1.2 | 1.53071 / 55.69 | element 7 |
| 12 | -4.3793 | d12 | air | asphere |
| 13 | -6.6156 | 0.6 | 1.53071 / 55.69 | element 8, asphere |
| 14 | 2110.9385 | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.33456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.374E-03 | -7.1504E-06 | 2.6514E-08 |
| 2 | 0 | 2.9661E-04 | -2.4559E-05 | 2.8487E-07 |
| 4 | 0 | 8.9788E-04 | 1.9516E-05 | 9.0737E-07 |
| 5 | -1.9133 | 1.3419E-02 | -1.0578E-03 | 3.699E-04 |
| 7 | 0 | -7.9343E-04 | -2.5815E-03 | 1.2054E-03 |
| 9 | -0.5997 | -2.4657E-03 | -1.2729E-03 | 4.2326E-04 |
| 12 | -0.9686 | 1.2715E-03 | 0 | 0 |
| 13 | 0 | 2.0349E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98001 | mm | 0.0239 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.33456 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.16983 | mm | 0.0407 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.33753 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.29834 | mm | 0.0692 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.33386 | mm | 0.00865 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.4 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Corrected misprint:** the radius of surface 14 is 2110.9385, not 21109.3853; the decimal point
  is one place off in the patent. With 2110.9385 the fourth lens group has -12.425 mm (printed
  -12.4255), and so do the focal lengths and back focuses of all positions. As printed the group has
  -12.462 mm. No other single change does this.
