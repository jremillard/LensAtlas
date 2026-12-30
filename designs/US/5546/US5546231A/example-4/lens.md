# Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4

- lens: US5546231A/example-4
- source: US5546231A
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 44.11
- f_number: 1.4
- half_field_deg: 26.8 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens employing plastic lenses". It has 10
elements and 6 aspheric surfaces. The focal length is 4.63 to 44.11 mm at f/1.4, with a half field
of 26.8 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 1.4 | 26.8 | 1 | 19.1 | 5.7 | 7.25 | 1.004795 |
| 2 | 14.75 | not given | not given | 11 | 9.1 | 3 | 9.95 | 0.9960178 |
| 3 | 44.11 | not given | 2.9 | 16.8 | 3.3 | 5.34 | 7.61 | 0.9973703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 15.243 | 7.5 | 1.5254 / 56.3 | element 2 |
| 3 | -68.53 | 0.2 | air | asphere |
| 4 | 16.191 | 3 | 1.48749 / 70.2 | element 3 |
| 5 | 41.272 | d5 | air |  |
| 6 | -82.963 | 0.55 | 1.72916 / 54.7 | element 4 |
| 7 | 5.157 | 2.45 | air |  |
| 8 | -10.238 | 1.2 | 1.5254 / 56.3 | element 5, asphere |
| 9 | 7.258 | 2.4 | 1.583 / 30 | element 6 |
| 10 | -34.737 | d10 | air | asphere |
| 11 | 16.256 | 2.8 | 1.492 / 57 | element 7, asphere |
| 12 | -50 | d12 | air |  |
| 13 | 16.387 | 4.3 | 1.5254 / 56.3 | element 8, asphere |
| 14 | -10.107 | 1.3 | 1.583 / 30 | element 9 |
| 15 | 11.047 | 4.6 | 1.5254 / 56.3 | element 10 |
| 16 | -11.397 | d16 | air | asphere |
| 17 | infinity | 4.9 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0096288 | 1.343E-06 | -9.56E-09 | 1.0825E-11 | 0 |
| 8 | -1.1619 | 7.5069E-06 | -4.0615E-06 | 1.898E-07 | -2.3593E-08 |
| 10 | 0.002835 | -1.2969E-04 | -4.1537E-06 | -3.1595E-07 | 1.3782E-08 |
| 11 | -2.796 | 5.5789E-05 | 2.3456E-07 | -6.8684E-08 | 1.1339E-09 |
| 13 | -0.16836 | -1.1359E-04 | -1.2646E-06 | 7.3131E-08 | -8.8392E-10 |
| 16 | -0.20647 | 1.5689E-04 | -1.1925E-06 | 5.4109E-08 | -7.8601E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 14.75 | mm | 0.059 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 44.11 | mm | 0.176 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The F-number of 1.4 is told for the wide end; the patent prints none for the other positions, and
  no image distance.
- Indices marked with a star in the patent belong to plastics.
- The picture stays in place within 0.05 mm over the three positions.
- Surface 3: "K = -9.628810^-3" and "A2 = -9.560010^-9" have lost their multiplication sign.
- Surface 3: A3 is printed as 1.0825 x 10^-1. No light passes with it; 10^-11 is used, the size that
  fits A1 and A2 and keeps the long end sharp. The digits of the power are a guess.
- The table was read by an AI from the text of the patent and traced before it was taken.
