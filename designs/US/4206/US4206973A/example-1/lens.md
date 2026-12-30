# Wide-angle lens, 9 elements, 100 mm, f/2.8

- lens: US4206973A/example-1
- source: US4206973A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective".
It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.08 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.845 | 14.98 | 1.6031 / 60.7 | element 1 |
| 2 | 771.918 | 0.61 | air |  |
| 3 | 166.237 | 5.31 | 1.62004 / 36.3 | element 2 |
| 4 | 44.714 | 18.82 | air |  |
| 5 | 174.208 | 7.55 | 1.63636 / 35.4 | element 3 |
| 6 | 583.384 | 6.12 | air |  |
| 7 | 559.282 | 3.27 | 1.62299 / 58.2 | element 4 |
| 8 | 50.794 | 10 | air |  |
| 9 | 89.876 | 44.33 | 1.7552 / 27.5 | element 5 |
| 10 | -392.261 | 8.16 | air |  |
| 11 | 403.404 | 21.63 | 1.6935 / 53.2 | element 6 |
| 12 | -76.404 | 5.06 | air |  |
| 13 | -83.343 | 4.73 | 1.80518 / 25.4 | element 7 |
| 14 | 159.769 | 3.8 | air |  |
| 15 | -320.816 | 10.78 | 1.6968 / 55.5 | element 8 |
| 16 | -69.38 | 0.61 | air |  |
| 17 | -447.604 | 8.65 | 1.6968 / 55.5 | element 9 |
| 18 | -126.982 | 151.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 151.5 | mm | 0.15 | printed | Example 1 in text.md |
| f_b | focal length of the group of lenses 1 to 4 | surfaces 1 to 8 | -59.1 | mm | 0.1 | printed | F_I in text.md |
| f_a | focal length of the group of lenses 1 to 3 | surfaces 1 to 6 | -230.8 | mm | 0.6 | printed | F_III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the fifth and the sixth lens; its exact place in this space is
  not printed.
- Radius 17 is printed as -47.604. Used: -447.604. The Petzval column of the table of coefficients
  (-0.091745 at surface 17) gives -447.6; the focal length becomes 99.99 and the image distance
  151.46.
- The text prints F_III as positive; it is negative as in the other examples and in condition 8.
- Space 6 closes to 2.5 for a near object at 1/10 of its size.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
