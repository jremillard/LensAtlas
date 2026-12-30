# Zoom lens, 13 elements, 1 to 2.84 mm, f/2.88 to 2.92

- lens: US6392817B1/embodiment-2
- source: US6392817B1
- example: Numerical value embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.84
- f_number: 2.88 to 2.92
- half_field_deg: 28.4 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens and optical
apparatus using the same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 2.84
mm at f/2.88 to 2.92, with a half field of 28.4 to 10.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 28.4 | 0.13 | 1.1 | 0.53 | 0.81 | 0.3710717 |
| 2 | 1.78 | not given | not given | 0.67 | 0.56 | 0.36 | 0.98 | 0.3710341 |
| 3 | 2.84 | 2.92 | 10.75 | 1.03 | 0.2 | 0.39 | 0.95 | 0.3752381 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.684 | 0.16 | 1.84666 / 23.9 | element 1 |
| 2 | 2.356 | 0.86 | 1.48749 / 70.2 | element 2 |
| 3 | -29.02 | 0.03 | air |  |
| 4 | 2.037 | 0.54 | 1.804 / 46.6 | element 3 |
| 5 | 7.688 | d5 | air |  |
| 6 | 14.342 | 0.09 | 1.882997 / 40.8 | element 4 |
| 7 | 0.653 | 0.33 | air |  |
| 8 | -4.359 | 0.08 | 1.517417 / 52.4 | element 5 |
| 9 | 0.727 | 0.39 | 1.84666 / 23.9 | element 6 |
| 10 | 2.729 | d10 | air |  |
| 11 | 2.01 | 0.23 | 1.58313 / 59.4 | element 7 |
| 12 | -1.94 | 0.14 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -2.628 | 0.08 | 1.84666 / 23.9 | element 8 |
| 15 | 1.363 | 0.34 | 1.719995 / 50.2 | element 9 |
| 16 | -3.364 | 0.03 | air |  |
| 17 | 3.68 | 0.29 | 1.6935 / 53.2 | element 10 |
| 18 | -1.822 | d18 | air | asphere |
| 19 | infinity | 0.19 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.2 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.12 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -9.48459 | -5.84372E-02 | 1.76173E-01 | -2.61393E+00 | 2.13105E+01 | -2.86457E+01 |
| 18 | -2.34704 | 2.27029E-03 | 2.25307E-02 | -2.22551E-01 | 4.13005E-01 | 3.45104E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical value embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.78 | mm | 0.00712 | printed | Numerical value embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2.84 | mm | 0.0114 | printed | Numerical value embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
