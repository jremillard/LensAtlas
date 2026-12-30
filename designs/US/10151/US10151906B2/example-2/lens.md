# Projection lens with an image inside, 20 elements, 5.4828 mm, f/1.98

- lens: US10151906B2/example-2
- source: US10151906B2
- example: Example 2, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.4828
- f_number: 1.98
- half_field_deg: 64.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection-type display apparatus, and imaging apparatus". It has 20 elements with 6 aspheric
surfaces. The focal length is 5.4828 mm at f/1.98, with a half field of 64.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 710 from surface 1.
- Stop: 22.6 behind surface 25, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.3844 | 3.601 | 1.53158 / 55.08 | asphere |
| 2 | -9.9632 | 7.4994 | air | asphere |
| 3 | 85.5421 | 2.5005 | 1.713 / 53.87 |  |
| 4 | 20.1143 | 6.3608 | air |  |
| 5 | 35.5193 | 1.8003 | 1.6968 / 55.53 | asphere |
| 6 | 15.0057 | 11.3123 | air |  |
| 7 | -22.9407 | 1.3991 | 1.59282 / 68.62 |  |
| 8 | -58.2228 | 2.4595 | air |  |
| 9 | -67.3107 | 5.7464 | 1.83481 / 42.72 |  |
| 10 | -30.6699 | 2.4998 | air |  |
| 11 | 58.6685 | 2.6358 | 1.90366 / 31.31 |  |
| 12 | 147.1726 | 26.1562 | air |  |
| 13 | 93.0136 | 6.393 | 1.497 / 81.54 |  |
| 14 | -31.028 | 0.2002 | air |  |
| 15 | 25.8974 | 11.1765 | 1.59282 / 68.62 |  |
| 16 | -28.169 | 1.3498 | 1.80518 / 25.46 |  |
| 17 | 28.169 | 9.6111 | 1.497 / 81.54 |  |
| 18 | -42.0166 | 5.0498 | air |  |
| 19 | 33.4464 | 6.001 | 1.491 / 57.58 | asphere |
| 20 | 47.1844 | 33.8319 | air | asphere |
| 21 | -219.0017 | 9.0213 | 1.834 / 37.16 | asphere |
| 22 | -32.5684 | 32.0065 | air |  |
| 23 | -63.658 | 7.7646 | 1.83481 / 42.72 |  |
| 24 | -28.1802 | 2.1006 | 1.84666 / 23.78 |  |
| 25 | -41.8317 | 35.7964 | air |  |
| 26 | -34.7977 | 1.499 | 1.89286 / 20.36 |  |
| 27 | 55.9464 | 0.8278 | air |  |
| 28 | 108.9972 | 4.5019 | 1.90366 / 31.31 |  |
| 29 | -47.2956 | 3.1914 | air |  |
| 30 | -19.8064 | 1.0038 | 1.69895 / 30.13 |  |
| 31 | 78.8491 | 8.8829 | 1.59282 / 68.62 |  |
| 32 | -30.5391 | 0.1997 | air |  |
| 33 | 265.3196 | 9.9574 | 1.497 / 81.54 |  |
| 34 | -37.5094 | 0.2003 | air |  |
| 35 | 91.2554 | 5.8881 | 1.89286 / 20.36 |  |
| 36 | -190.3385 | 18.4453 | air |  |
| 37 | infinity | 73 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | 0.0001572073 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.762574479 | 2.341641899E-03 | -2.168564169E-05 | -1.158971105E-05 | 9.492569075E-07 | -3.651209106E-08 | 6.283036594E-10 | 1.091369086E-11 | -1.127869672E-12 | 3.991056837E-14 | -8.362634774E-16 | 1.054357893E-17 | -7.129531196E-20 | 1.77053902E-22 | 1.275920991E-25 |
| 2 | -4.948303644 | 1.857823304E-03 | -4.042122645E-05 | 2.340227731E-05 | -3.731605849E-06 | 2.377828953E-07 | -6.778995393E-09 | 6.208627231E-11 | -1.191185689E-12 | 1.548338887E-13 | -4.781380761E-15 | 1.226781586E-17 | 1.900595378E-18 | -3.549780231E-20 | 2.032349459E-22 |
| 5 | 0 | 0 | -1.892017932E-05 | 0 | 1.070373098E-08 | 0 | 1.192117171E-11 | 0 | 1.61560865E-15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -29.11079643 | 2.618244629E-04 | -1.79770459E-05 | -1.211955387E-05 | 7.854495304E-06 | -2.615535228E-06 | 2.627605878E-07 | 1.343656221E-08 | -4.425421214E-09 | 2.065535536E-10 | 8.470030072E-12 | 9.069428403E-14 | -1.435607631E-13 | 9.152103329E-15 | -1.756585341E-16 |
| 20 | 5.117107563 | -3.038708695E-04 | 2.002397248E-04 | 6.917182193E-07 | -1.191935543E-05 | 1.857309005E-06 | -9.713763453E-08 | -2.737894216E-09 | 3.131968489E-10 | 1.703990736E-11 | -1.14583604E-12 | 5.02395968E-14 | -1.945326094E-14 | 1.632151335E-15 | -3.985061467E-17 |
| 21 | 0 | 0 | -1.796231891E-06 | 0 | -3.051151602E-09 | 0 | 1.342699602E-12 | 0 | 4.605173808E-16 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4828 | mm | 0.0219 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
