# Zoom lens, 3 elements, 39.3 to 77.5 mm, f/4 to 8

- lens: US5327290A/example-11
- source: US5327290A
- example: Example 11 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 77.5
- f_number: 4 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 3 elements and 5 aspheric surfaces. The focal length is 39.3 to 77.5 mm at f/4 to 8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: not given. Use surface 2. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 39.3 | 4 | 22.768 | 11.73171 |
| 2 | 55.2 | 5.7 | 16.425 | 28.96665 |
| 3 | 77.5 | 8 | 11.908 | 53.1567 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.716 | 1.222 | 1.8335 / 21 | element 1, asphere |
| 2 | -64.476 | 7.065 | air | asphere |
| 3 | -188.456 | 4.548 | 1.5168 / 64.2 | element 2 |
| 4 | -12.087 | d4 | air | asphere |
| 5 | -50.454 | 1 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 45.05 | d6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.5018 | -3.2667E-05 | -1.9314E-07 | -2.6162E-08 | 7.5722E-10 | -1.3941E-11 |
| 2 | -1.94829 | 2.8608E-05 | 1.8842E-07 | -2.4996E-09 | 4.938E-11 | -6.727E-12 |
| 4 | 0.002 | 4.109E-05 | 3.7818E-08 | 5.8283E-10 | 3.6793E-11 | -3.458E-13 |
| 5 | 1.7377 | 4.8509E-05 | -2.3791E-07 | 2.1497E-09 | -4.2474E-11 | 1.7971E-13 |
| 6 | -3.1359 | 2.9356E-05 | 2.9483E-08 | -2.543E-09 | 7.9055E-12 | 4.0582E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 55.2 | mm | 0.221 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the first lens is printed 7.66. The printed sums of all spaces (41.818, 38.975
  and 40.958) are 0.595 smaller than with 7.66 at all three settings, so it is 7.065; then the focal
  lengths follow too. 7.065 is used here.
- The table also has a "restrictor" 5.215, 8.715 and 15.215 in front of the first lens, a hole that
  only cuts off stray light. It is left out.
- The place of the stop is not in the table. Surface 2 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.
