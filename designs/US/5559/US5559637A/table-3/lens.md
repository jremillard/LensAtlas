# Optics of a virtual-reality helmet with an intermediate picture, 5 plastic lenses, field 60 degrees, f = 15 mm

- lens: US5559637A/table-3
- source: US5559637A
- example: Table 3, Example 3
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3.0
- half_field_deg: 30.0
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece with a relay by Corning for a helmet display. The table runs from the eye to the small
screen. 5 lenses of acrylic and styrene form a first picture near the thick field lens and carry it
on to the screen. A thick lens with a wavy aspheric form next to the screen flattens the picture
without a strong negative lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the e line (546.1 nm). The patent names acrylic and styrene only; 1.49354 and
  1.59529 are used, with which the printed focal lengths follow.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | pupil of the eye, stop |
| 2 | -32.302 | 8 | 1.49354 / 57.2 | ACRYLIC |
| 3 | -18.3471 | 54.19995 | air | asphere |
| 4 | 118.5313 | 19.47312 | 1.49354 / 57.2 | ACRYLIC |
| 5 | -49.4826 | 100.1716 | air | asphere |
| 6 | 15.9114 | 11 | 1.49354 / 57.2 | ACRYLIC |
| 7 | -15.4065 | 2.38381 | air | asphere |
| 8 | -13.9051 | 2 | 1.59529 / 30.9 | STYRENE, asphere |
| 9 | -323.8162 | 13.40627 | air |  |
| 10 | 26.7236 | 5 | 1.49354 / 57.2 | ACRYLIC, asphere |
| 11 | -11.2537 | 9.45891 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.6562E-05 | -3.6438E-07 | -3.6062E-10 | 6.6081E-12 | 1.7679E-14 | -1.2069E-16 |
| 5 | 0 | -2.9376E-06 | 2.4968E-10 | 2.427E-12 | 1.781E-15 | -3.8721E-18 | 1.4407E-21 |
| 7 | -3 | 8.534E-05 | -9.5896E-07 | 1.2808E-08 | -1.5451E-10 | -2.6787E-12 | 5.019E-14 |
| 8 | 0 | 1.3609E-04 | -1.1981E-07 | -3.2628E-08 | 4.607E-11 | 7.3363E-12 | -6.2999E-14 |
| 10 | 4.9135 | -6.588E-04 | 1.6493E-06 | 1.5797E-08 | -1.0563E-10 | -2.953E-12 | 1.8482E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -14.9999 | mm | 0.06 | printed | below the table |
| length | distance from the eye to the screen |  | 245.094 | mm | 0.98 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
