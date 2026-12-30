# Zoom lens, 14 elements, 22.75 to 155.47 mm, f/4.6 to 5.8

- lens: US6081385A/embodiment-2
- source: US6081385A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.75 to 155.47
- f_number: 4.6 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system design and production method". It
has 14 elements and 4 aspheric surfaces. The focal length is 22.75 to 155.47 mm at f/4.6 to 5.8. The
table gives 3 positions.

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

| position | focal length | F-number | d6 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 22.75 | 4.6 | 1.3 | 15.174 | 4.45 | 33.00185 |
| 2 | 60 | 5.22 | 18.806 | 7.64 | 0.372 | 52.10928 |
| 3 | 155.47 | 5.8 | 33.718 | 1.2 | 0.7 | 63.36229 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.212 | 0.85 | 1.8335 / 21 | element 1 |
| 2 | 46.411 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 46.411 | 5.611 | 1.60311 / 60.74 | element 3 |
| 4 | -1533.625 | 0.1 | air |  |
| 5 | 37.479 | 3.192 | 1.4931 / 83.58 | element 4 |
| 6 | 80.254 | d6 | air |  |
| 7 | 55.942 | 1.885 | 1.76743 / 49.48 | element 5, asphere |
| 8 | 11.445 | 5.063 | air |  |
| 9 | -23.786 | 0.85 | 1.7545 / 51.57 | element 6 |
| 10 | 76.08 | 0.1 | air |  |
| 11 | 30.979 | 2.383 | 1.8335 / 21 | element 7 |
| 12 | -51.984 | 3.062 | air |  |
| 13 | -14.519 | 0.85 | 1.7545 / 51.57 | element 8 |
| 14 | -33.01 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 18.695 | 3.912 | 1.51823 / 58.96 | element 9 |
| 17 | -76.828 | 0.117 | air |  |
| 18 | 17.787 | 5.364 | 1.48749 / 70.44 | element 10 |
| 19 | -191.752 | 0.1 | air |  |
| 20 | -1380.472 | 1.305 | 1.84666 | element 11 |
| 21 | 22.105 | d21 | air | asphere |
| 22 | 13.823 | 2.946 | 1.51742 / 52.15 | element 12 |
| 23 | -38.168 | 0.1 | air |  |
| 24 | 203.761 | 0.85 | 1.76743 / 49.48 | element 13, asphere |
| 25 | 15.784 | 5.907 | air | asphere |
| 26 | 41.896 | 1.417 | 1.67339 / 29.25 | element 14 |
| 27 | 183.628 | d27 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.3382026E-05 | 9.8519488E-08 | -2.0533289E-09 | 1.4078856E-11 | -2.8051717E-14 |
| 21 | 0 | 5.6033831E-05 | 2.0859596E-07 | -8.9435819E-10 | -3.2902126E-11 | 1.4244659E-12 |
| 24 | 0 | 2.4244833E-06 | -1.8608783E-06 | 6.5868793E-08 | -1.535666E-09 | 1.5529677E-11 |
| 25 | 0 | 5.2954566E-05 | -1.5597732E-06 | 5.6109687E-08 | -1.3012153E-09 | 1.394566E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.75 | mm | 0.091 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 155.47 | mm | 0.622 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent has lost the minus signs of the exponents of the aspheric terms ("x 10^7"
  instead of 10^-7). With minus signs the light on the axis comes together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
