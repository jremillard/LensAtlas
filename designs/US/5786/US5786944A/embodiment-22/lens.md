# Zoom lens for a camera, 9 elements, 153.7 to 296.2 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-22
- source: US5786944A
- example: Twenty-second Embodiment, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 153.7 to 296.2
- f_number: 4.6 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A long zoom lens by Minolta for a camera without a mirror on 35 mm film. 9 elements, 3 aspheric
surfaces. The groups have positive, positive and negative power.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 153.7 | 4.6 | 16.776 | 14.403 | 28.7985 |
| 2 | 225 | 5.2 | 22.304 | 6.548 | 57.2092 |
| 3 | 296.2 | 5.7 | 25.867 | 1.875 | 85.0464 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.686 | 11.1 | 1.75450 / 51.57 | element 1 |
| 2 | -345.999 | 3.2 | air |  |
| 3 | -233.734 | 2.5 | 1.84666 / 23.82 | element 2 |
| 4 | 130.104 | d4 | air |  |
| 5 | infinity | 2.81 | air | stop |
| 6 | -3000.03 | 1.5 | 1.48749 / 70.44 | element 3, asphere |
| 7 | 74.051 | 0.1 | air |  |
| 8 | 33.273 | 3.79 | 1.59270 / 35.45 | element 4 |
| 9 | 36.365 | 4.36 | air |  |
| 10 | -4379.242 | 1.65 | 1.84666 / 23.82 | element 5 |
| 11 | 71.395 | 9.9 | 1.58144 / 40.89 | element 6 |
| 12 | -35.758 | 4.994 | air |  |
| 13 | infinity | d13 | air | flare cutter |
| 14 | -72.87 | 1.5 | 1.87800 / 38.14 | element 7 |
| 15 | 20.034 | 0.13 | air |  |
| 16 | 20.584 | 10.6 | 1.67339 / 29.25 | element 8, asphere |
| 17 | -17.57 | 0.26 | air |  |
| 18 | -16.447 | 1.5 | 1.87800 / 38.14 | element 9 |
| 19 | -100.155 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -8.8605E-06 | 5.9406E-09 | -1.0728E-10 | 5.2575E-13 | -9.0447E-16 | -2.8885E-19 | 5.3635E-22 |
| 16 | 0 | -8.4751E-07 | -1.0095E-08 | 8.0736E-10 | -1.5887E-13 | -6.5737E-14 | -3.9966E-16 | 9.8706E-18 |
| 19 | 0 | -9.9933E-06 | 1.2268E-08 | -2.7224E-10 | 3.4258E-12 | 1.3922E-14 | -1.828E-16 | -2.8732E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 153.7 | mm | 0.6148 | printed | lens table of Twenty-second Embodiment in text.md |
| f_2 | focal length | position 2 | 225 | mm | 0.9 | printed | lens table of Twenty-second Embodiment in text.md |
| f_3 | focal length | position 3 | 296.2 | mm | 1.1848 | printed | lens table of Twenty-second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated: 28.799,
  57.209, 85.046 mm at the 3 positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
