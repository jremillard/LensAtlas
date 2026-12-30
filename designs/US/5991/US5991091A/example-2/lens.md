# Zoom lens, 11 elements, 28.79 to 77.2 mm, f/3.3 to 5.8

- lens: US5991091A/example-2
- source: US5991091A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.79 to 77.2
- f_number: 3.3 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having vibration compensating
function". It has 11 elements and 1 aspheric surface. The focal length is 28.79 to 77.2 mm at f/3.3
to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 | d18 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.79 | 3.3 | 34 | 0.5 | 1.5 | 2 | 37.88459 |
| 2 | 50 | not given | 11.86 | 0.5 | 7.77 | 11.77 | 37.92054 |
| 3 | 77.2 | 5.8 | 1.27 | 0.5 | 18.04 | 22.08 | 37.97897 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.78 | 4.7 | 1.51633 / 64.2 | element 1 |
| 2 | 19196.25 | 0.2 | air |  |
| 3 | 77.73 | 1.5 | 1.8061 / 41 | element 2 |
| 4 | 19.15 | 9.5 | air |  |
| 5 | -117.62 | 1.3 | 1.62299 / 58.2 | element 3 |
| 6 | 53.44 | 0.2 | air |  |
| 7 | 30.49 | 4.3 | 1.76182 / 26.5 | element 4 |
| 8 | 101.37 | d8 | air |  |
| 9 | 17.82 | 3 | 1.6968 / 55.5 | element 5 |
| 10 | 36.69 | 0.2 | air |  |
| 11 | 18.53 | 3.5 | 1.834 / 37.2 | element 6 |
| 12 | 28.54 | 1.3 | air |  |
| 13 | 35.25 | 1.2 | 1.80518 / 25.4 | element 7 |
| 14 | 14.11 | 3.5 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 30.85 | 1 | 1.69895 / 30.1 | element 8 |
| 17 | 13.31 | 4 | 1.60562 / 43.7 | element 9 |
| 18 | -101.25 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -254.35 | 1.3 | 1.834 / 37.2 | element 10 |
| 21 | 45.73 | 1 | air |  |
| 22 | 56.22 | 4.7 | 1.57501 / 41.5 | element 11 |
| 23 | -58.55 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 3.15E-05 | 1.42E-07 | 5.452E-10 | 1.628E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.79 | mm | 0.115 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- On the axis the image is about ten times less sharp at the long end than in examples 1 and 3 (blur
  0.12 mm). One digit of the terms of surface 14 may be wrong; with A10 = 1.228 x 10^-11, for
  example, the blur is 0.01 mm. The terms are kept as printed.
- The minus signs of the exponents of the aspheric terms are missing in the text ("8.395D 06"). They
  are put back: with them the light comes to a focus at all three positions.
- Surface 19 is a second stop that only cuts stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
