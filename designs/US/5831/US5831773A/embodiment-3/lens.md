# Zoom lens, 11 elements, 0.91414 to 1.73881 mm, f/4.08

- lens: US5831773A/embodiment-3
- source: US5831773A
- example: TABLE 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.91414 to 1.73881
- f_number: 4.08
- half_field_deg: 53.4 to 36.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.91414 to 1.73881 mm at f/4.08, with a half field of 53.4 to 36.85
degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 4.08 | 53.4 | 1.74515 | 2.2438 |
| 2 | 1.49254 | infinity | 4.08 | not given | 0.44752 | 2.91417 |
| 3 | 1.73881 | infinity | 4.08 | 36.85 | 0.07438 | 3.24936 |
| 4 | 0.98198 | 37.9782 | not given | not given | 1.81738 | 2.244037 |
| 5 | 1.4656 | 57.6797 | not given | not given | 0.49591 | 2.914346 |
| 6 | 1.7074 | 67.5305 | not given | not given | 0.11592 | 3.249488 |
| 7 | 0.91414 | 5.7991 | not given | not given | 2.11455 | 2.250889 |
| 8 | 1.309 | 5.7991 | not given | not given | 0.81693 | 2.929959 |
| 9 | 1.4946 | 5.7991 | not given | not given | 0.44379 | 3.270804 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8202 | 0.1269 | 1.79631 / 40.9 | element 1 |
| 2 | 0.9266 | 1.0448 | air | asphere |
| 3 | 1363.4381 | 0.1194 | 1.796681 / 45.37 | element 2 |
| 4 | 1.3637 | 0.3731 | 1.51823 / 58.9 | element 3 |
| 5 | 2.5259 | 0.0455 | air |  |
| 6 | 2.0454 | 0.4104 | 1.804581 / 25.5 | element 4 |
| 7 | -36.5618 | d7 | air |  |
| 8 | 1.7254 | 0.209 | 1.58913 / 61.09 | element 5 |
| 9 | -24.7731 | 0.0075 | air |  |
| 10 | 2.6185 | 0.1642 | 1.58913 / 61.09 | element 6 |
| 11 | 9.1768 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | 9.2856 | 0.597 | 1.5168 / 64.1 | element 7 |
| 14 | -0.8852 | 0.2537 | 1.79631 / 40.9 | element 8 |
| 15 | 7.3827 | 0.0373 | air |  |
| 16 | -12.2771 | 0.1306 | 1.80384 / 33.89 | element 9 |
| 17 | 1.2824 | 0.3731 | 1.48749 / 70.41 | element 10 |
| 18 | -1.4008 | 0.0075 | air |  |
| 19 | -14.3429 | 0.1642 | 1.58913 / 61.09 | element 11 |
| 20 | -1.9553 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8838 | 3.7725E-02 | 8.7803E-04 | 1.3662E-02 | -2.0955E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.2438 | mm | 0.004 | printed | TABLE 4 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.91417 | mm | 0.004 | printed | TABLE 4 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.24936 | mm | 0.004 | printed | TABLE 4 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.24406 | mm | 0.003 | printed | TABLE 4 in text.md |
| image_5 | image distance from the last surface | position 5 | 2.91443 | mm | 0.003 | printed | TABLE 4 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.24962 | mm | 0.003 | printed | TABLE 4 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.2509 | mm | 0.003 | printed | TABLE 4 in text.md |
| image_8 | image distance from the last surface | position 8 | 2.93002 | mm | 0.003 | printed | TABLE 4 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.2709 | mm | 0.003 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.025, -0.025, -0.025, -0.12786, -0.19084,
  -0.22233) are 1 to 6 percent smaller than those of the trace; the printed image distances agree
  with the trace.
- A flare stop that moves by itself is -0.01493, 0.14925 and 0.26119 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.
