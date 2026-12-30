# Projection zoom lens with an image inside, 18 elements, 4.43 to 4.53 mm, f/2.39

- lens: US10895717B2/example-5
- source: US10895717B2
- example: Example 5, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.43 to 4.53
- f_number: 2.39
- half_field_deg: 65.4 to 64.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 18 elements with 4 aspheric surfaces. The
focal length is 4.43 to 4.53 mm at f/2.39, with a half field of 65.4 to 64.8 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 25. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.39 | 65.4 | 1.915 | 14.984 | 24.548 | 901.129 |
| 2 | 4.53 | 2.39 | 64.8 | 2.086 | 14.073 | 25.289 | infinity |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.1848 | 2.674 | 1.53158 / 55.08 | asphere |
| 2 | -33.9096 | 5.527 | air | asphere |
| 3 | 34.9985 | 2.849 | 1.53158 / 55.08 | asphere |
| 4 | 119.4115 | 2.39 | air | asphere |
| 5 | 25.358 | 1.135 | 1.90366 / 31.31 |  |
| 6 | 13.6032 | 6.181 | air |  |
| 7 | 22.5643 | 0.851 | 1.8 / 29.84 |  |
| 8 | 11.3714 | 9.24 | air |  |
| 9 | -26.0416 | 1.907 | 1.6968 / 55.53 |  |
| 10 | 23.174 | d10 | air |  |
| 11 | 67.8288 | 7.866 | 1.64769 / 33.79 |  |
| 12 | -28.7346 | d12 | air |  |
| 13 | 43.028 | 8.292 | 1.66672 / 48.32 |  |
| 14 | -43.3737 | d14 | air |  |
| 15 | 109.9613 | 6.763 | 1.6516 / 58.55 |  |
| 16 | -15.709 | 2.018 | 1.80518 / 25.46 |  |
| 17 | 22.6406 | 4.945 | 1.497 / 81.61 |  |
| 18 | -25.9247 | 1.362 | air |  |
| 19 | 57.3307 | 3.701 | 1.7859 / 44.20 |  |
| 20 | -107.1132 | 44.525 | air |  |
| 21 | 48.1672 | 5.781 | 1.58313 / 59.37 |  |
| 22 | -68.6401 | 48.175 | air |  |
| 23 | 179.5776 | 6.8 | 1.5168 / 64.20 |  |
| 24 | -19.6451 | 1.397 | 1.72047 / 34.71 |  |
| 25 | -38.8077 | 33.091 | air |  |
| 26 | -49.4705 | 2.058 | 1.85026 / 32.27 |  |
| 27 | 38.5492 | 4.618 | 1.497 / 81.54 |  |
| 28 | -42.5481 | 0.164 | air |  |
| 29 | 48.8336 | 4.56 | 1.497 / 81.61 |  |
| 30 | -60.3899 | 1.658 | air |  |
| 31 | 57.6892 | 2.417 | 1.89286 / 20.36 |  |
| 32 | 1495.6299 | 12.751 | air |  |
| 33 | infinity | 49.915 | 1.51633 / 64.14 | plane plate |
| 34 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.407593913 | 6.984922576E-03 | -4.013586781E-04 | -3.381453412E-06 | 1.332296541E-06 | -3.709376522E-08 | -1.666832538E-09 | 9.913840439E-11 | 4.925745026E-13 | -1.189288158E-13 | 9.665214038E-16 | 7.913238434E-17 | -1.19333056E-18 | -3.006399509E-20 | 5.941720574E-22 | 6.099456476E-24 | -1.433388857E-25 | -5.120106107E-28 | 1.378132854E-29 |
| 2 | -4.656026123 | 6.555107615E-03 | -4.160832731E-04 | 7.690279972E-06 | -6.511253427E-07 | 1.133627009E-07 | -6.109229498E-09 | -3.306948571E-12 | 1.172138491E-11 | -2.832075226E-13 | -8.634551076E-15 | 3.872301101E-16 | 3.169293744E-18 | -3.120864042E-19 | 2.045553568E-21 | 7.671616585E-23 | -3.672886353E-25 | -2.43458586E-26 | 2.573754902E-28 |
| 3 | -0.01171866 | -1.384552827E-03 | -1.895250907E-05 | 9.382745492E-06 | -6.770370208E-08 | -2.662675634E-08 | 3.899231224E-10 | 4.199285761E-11 | -7.700671366E-13 | -4.019797891E-14 | 8.119803563E-16 | 2.384519365E-17 | -5.005150476E-19 | -8.542752275E-21 | 1.807262885E-22 | 1.689588246E-24 | -3.543546631E-26 | -1.414015044E-28 | 2.914426163E-30 |
| 4 | -24.11110938 | -2.096906806E-03 | 2.177189817E-04 | 1.599466557E-06 | -6.980126066E-07 | 2.057608328E-08 | 1.32109147E-09 | -6.602569315E-11 | -1.492690184E-12 | 9.375711096E-14 | 1.026049484E-15 | -7.41307771E-17 | -4.215051882E-19 | 3.364759665E-20 | 9.574801106E-23 | -8.197833771E-24 | -9.55339018E-27 | 8.310589686E-28 | 9.766628305E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.43 | mm | 0.0177 | printed | Table 13 |
| f_2 | focal length (absolute value) | position 2 | 4.53 | mm | 0.0181 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
