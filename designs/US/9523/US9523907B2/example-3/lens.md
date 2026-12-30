# Projection zoom lens, 21 elements, -9.214 mm, f/2.784

- lens: US9523907B2/example-3
- source: US9523907B2
- example: Example 3, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: -9.214
- f_number: 2.784
- half_field_deg: 54.622
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Zoom optical system and image projection apparatus
having the same". It has 21 elements with 5 aspheric surfaces. The focal length is -9.214 mm at
f/2.784, with a half field of 54.622 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d20 | d28 | d39 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | -9.214 | 2.784 | 54.622 | 22.465 | 34.449 | 8.614 | 889 |
| 2 | not given | 2.784 | not given | 42.237 | 14.336 | 8.877 | 889 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.369 | 0.774 | 1.487 / 70.23 | asphere |
| 2 | 17.369 | 4.423 | air | asphere |
| 3 | 21.179 | 0.85 | 1.835 / 42.73 | asphere |
| 4 | 10.784 | 11.841 | air | asphere |
| 5 | -29.007 | 0.65 | 1.835 / 42.73 |  |
| 6 | 30.813 | 2.064 | air |  |
| 7 | 267.289 | 4.54 | 1.762 / 26.52 |  |
| 8 | -30.978 | 3.561 | air |  |
| 9 | 62.244 | 2.861 | 1.808 / 22.76 |  |
| 10 | -92.345 | 11.421 | air |  |
| 11 | 22.885 | 3.036 | 1.487 / 70.23 |  |
| 12 | -46.171 | 1.5 | air |  |
| 13 | 82.795 | 0.65 | 1.762 / 26.52 |  |
| 14 | 13.218 | 0.572 | air |  |
| 15 | 13.872 | 3.536 | 1.487 / 70.23 |  |
| 16 | -32.804 | 17.959 | air |  |
| 17 | -11.188 | 0.953 | 1.487 / 70.23 |  |
| 18 | -16.906 | 5.985 | air |  |
| 19 | 32.56 | 7.812 | 1.487 / 70.23 |  |
| 20 | -30.052 | d20 | air | asphere |
| 21 | 49.177 | 8.201 | 1.734 / 51.47 |  |
| 22 | -100.943 | 0.5 | air |  |
| 23 | 52.372 | 4.867 | 1.804 / 46.58 |  |
| 24 | 4915.533 | 2.478 | air |  |
| 25 | -81.074 | 0.65 | 1.689 / 31.07 |  |
| 26 | 28.796 | 0.5 | air |  |
| 27 | 20.391 | 3.728 | 1.755 / 52.32 |  |
| 28 | 18.79 | d28 | air |  |
| 29 | 33.192 | 5.329 | 1.755 / 52.32 |  |
| 30 | -181.901 | 0.5 | air |  |
| 31 | 41.472 | 3.896 | 1.801 / 34.97 |  |
| 32 | -179.759 | 0.843 | air |  |
| 33 | -90.214 | 0.65 | 1.808 / 22.76 |  |
| 34 | 64.075 | 16.976 | air |  |
| 35 | infinity | 7.043 | air | stop |
| 36 | -10.693 | 0.747 | 1.808 / 22.76 |  |
| 37 | 1883.106 | 1.419 | air |  |
| 38 | -191.842 | 13.27 | 1.755 / 52.32 |  |
| 39 | -19.615 | d39 | air |  |
| 40 | 227.387 | 3.636 | 1.755 / 52.32 |  |
| 41 | -85.982 | 0.5 | air |  |
| 42 | 48.688 | 3.753 | 1.755 / 52.32 |  |
| 43 | 180.2 | 40 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.0686E-05 | -4.7273E-08 | 6.83E-11 | -2.3234E-14 |
| 2 | 0 | 4.11008E-05 | 2.0636E-08 | 1.1054E-09 | -5.8929E-12 |
| 3 | 0 | 2.1789E-05 | -7.2106E-08 | 4.4582E-11 | 1.6739E-12 |
| 4 | 0 | 2.6836E-05 | -7.2885E-07 | 4.8972E-09 | -2.234E-11 |
| 20 | 0 | 6.8036E-05 | -2.1694E-07 | 5.5164E-10 | -5.4511E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -9.214 | mm | 0.0921 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a zoom ratio of 1.3. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The last surface is missing in the table: only the distance 40 behind it is printed. Its radius,
  180.2, is calculated from the printed focal length. With it the image also lies at the printed
  place within 0.13 mm and the printed zoom ratio comes out.
- The table was read by an AI from the text of the patent and traced before it was taken.
