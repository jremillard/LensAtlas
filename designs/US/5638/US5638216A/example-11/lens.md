# Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.6

- lens: US5638216A/example-11
- source: US5638216A
- example: Example 11 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.9
- f_number: 1.6 to 2.6
- half_field_deg: 29.55 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 1 to 9.9 mm at f/1.6 to 2.6, with a half field of 29.55 to 3.25
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 29.55 | 0.15 | 3.5 | 1.27 | 0.9885751 |
| 2 | 3.32 | not given | not given | 2.2 | 1.45 | 0.59 | 1.678911 |
| 3 | 9.9 | 2.6 | 3.25 | 3.41 | 0.25 | 1.27 | 0.9790098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3785 | 0.2301 | 1.84666 / 23.8 | element 1 |
| 2 | 4.0961 | 0.885 | 1.51633 / 64.2 | element 2 |
| 3 | -45.483 | 0.0354 | air |  |
| 4 | 3.7684 | 0.531 | 1.6968 / 55.5 | element 3 |
| 5 | 12.943 | d5 | air |  |
| 6 | 6.7097 | 0.1239 | 1.7725 / 49.6 | element 4 |
| 7 | 1.0902 | 0.5151 | air |  |
| 8 | -1.8321 | 0.1239 | 1.6968 / 55.5 | element 5 |
| 9 | 3.2507 | 0.1947 | air |  |
| 10 | 3.3097 | 0.3009 | 1.84666 / 23.8 | element 6 |
| 11 | -17.7829 | d11 | air |  |
| 12 | infinity | 0.1947 | air | stop |
| 13 | 4.5583 | 0.5664 | 1.6968 / 55.5 | element 7 |
| 14 | -4.6963 | 0.5284 | air |  |
| 15 | -2.2258 | 0.177 | 1.68893 / 31.1 | element 8 |
| 16 | -3.6822 | d16 | air |  |
| 17 | 2.842 | 0.1239 | 1.84666 / 23.8 | element 9 |
| 18 | 1.53 | 0.9735 | 1.58313 / 59.4 | element 10 |
| 19 | -3.14 | 1.1504 | air | asphere |
| 20 | infinity | 0.885 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -3.31056 | 1.02851E-03 | -1.89186E-03 | -4.09005E-04 | -1.36302E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 3.32 | mm | 0.0133 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.0396 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 17 is printed as -3.6822, the same as surface 16. That is an error of the
  print: the lens would not form a picture. The radius 2.842 is calculated from the focal lengths;
  it gives all three within 0.15 % (example 10, almost the same lens, has 2.8546). Its true value
  may differ by about 1 %.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
