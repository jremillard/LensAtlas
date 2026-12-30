# Zoom lens, 12 elements, 22.5 to 78 mm, f/4.1 to 5.67

- lens: US5815321A/embodiment-1
- source: US5815321A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 78
- f_number: 4.1 to 5.67
- half_field_deg: 37.5 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 22.5 to 78 mm at f/4.1 to 5.67, with a half field of 37.5 to
12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | 37.5 | 1.87 | 9.806 | 5.4 | 30.67468 |
| 2 | 50.5 | 5.21 | not given | 14.604 | 4.189 | 1.21 | 44.32456 |
| 3 | 78 | 5.67 | 12.5 | 21.719 | 1.81 | 0.77 | 48.80653 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.189 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 49.269 | 6.1 | 1.58913 / 61.11 | element 2 |
| 3 | -507.117 | 0.1 | air |  |
| 4 | 29.478 | 4.56 | 1.7545 / 51.57 | element 3 |
| 5 | 56.439 | d5 | air |  |
| 6 | 36.467 | 1.1 | 1.834 / 37.05 | element 4 |
| 7 | 9.278 | 5.09 | air |  |
| 8 | -31.258 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 21.659 | 0.1 | air |  |
| 10 | 16.555 | 3.7 | 1.7985 / 22.6 | element 6 |
| 11 | -52.248 | 0.92 | air |  |
| 12 | -16.197 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -46.193 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 25.517 | 3.35 | 1.60311 / 60.74 | element 8 |
| 16 | -24.538 | 0.1 | air |  |
| 17 | 24.105 | 5 | 1.51742 / 52.15 | element 9 |
| 18 | -12.147 | 1.34 | 1.80741 / 31.59 | element 10 |
| 19 | 62.656 | d19 | air |  |
| 20 | 28.821 | 4.76 | 1.51742 / 52.15 | element 11 |
| 21 | -17.785 | 1.62 | air |  |
| 22 | -128.506 | 1.44 | 1.8075 / 35.43 | element 12, asphere |
| 23 | 33.569 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -7.1856E-05 | -2.6052E-07 | 2.2685E-10 | -1.1743E-11 | 1.502E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 22 is printed as +0.71856 x 10^-4 and taken with a minus sign,
  as in embodiments 4, 6 and 7. The axis is then sharp within 0.02 mm at all positions; as printed
  it misses by 0.8 mm.
- Embodiments 1 to 3 and the comparison example are this same lens; they differ in the movements for
  focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
