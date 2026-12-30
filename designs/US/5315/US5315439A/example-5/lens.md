# Zoom lens, 7 elements, 29 to 77.32 mm, f/3.5 to 8.5

- lens: US5315439A/example-5
- source: US5315439A
- example: Example 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.32
- f_number: 3.5 to 8.5
- half_field_deg: 36.9 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 29 to 77.32 mm at f/3.5 to 8.5, with a half
field of 36.9 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 36.9 | 3.3 | 11.13 | 8.3 |
| 2 | 50.01 | 5.9 | 22.9 | 7.14 | 5.34 | 27.13 |
| 3 | 77.32 | 8.5 | 15.4 | 10 | 2.35 | 50.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.091 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | -158.262 | 2.11 | air |  |
| 3 | 172.771 | 4.12 | 1.6968 / 55.5 | element 2 |
| 4 | -36.48 | d4 | air |  |
| 5 | -20.537 | 5.26 | 1.7859 / 44.2 | element 3, asphere |
| 6 | -928.676 | 2.33 | air |  |
| 7 | 17.816 | 2.3 | 1.80518 / 25.4 | element 4 |
| 8 | 13.815 | 7 | 1.58913 / 61.2 | element 5 |
| 9 | -15.87 | d9 | air | asphere |
| 10 | -52.722 | 2.95 | 1.68893 / 31.1 | element 6, asphere |
| 11 | -24.052 | 3.18 | air |  |
| 12 | -11.747 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 329.855 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -3.3845769E-05 | -2.9857214E-07 | 9.7450605E-10 |
| 9 | 0 | 8.2760916E-05 | 1.8424225E-07 | 3.9884961E-10 |
| 10 | 0 | 4.4248919E-05 | 3.7472218E-07 | -9.7513187E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.3 | mm | 0.174 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.13 | mm | 0.30006 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 77.32 | mm | 0.309 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.91 | mm | 0.46392 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten of most aspheric coefficients are missing in the text of the patent. Used here:
  10^-4 for A4, 10^-6 for A6 and 10^-9 for A8. Of 48 possible sets this one gives the sharpest
  image.
- The focal length of the third position is printed as 72.32. US5363243A, example 3, prints 77.32
  for the same lens, and the table gives 77.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
