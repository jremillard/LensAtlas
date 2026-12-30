# Projection lens of a rangefinder, 3 elements, 10 to 15.5 mm, f/2.06

- lens: US5341186A/light-projection-3
- source: US5341186A
- example: Example 3 [Light Projection System], in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 15.5
- f_number: 2.06
- half_field_deg: 9.1 to 5.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that sends out the light of an autofocus rangefinder, by Olympus Optical Co., Ltd. from the
patent "Active autofocusing type rangefinder optical system". It has 3 elements and 4 aspheric
surfaces. The focal length is 10 to 15.5 mm at f/2.06, with a half field of 9.1 to 5.9 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 10 | 2.06 | 9.1 | 1.315 | 9.035 | 10.609163 |
| 2 | 12.5 | 2.06 | 7.3 | 3.316 | 7.76 | 10.590585 |
| 3 | 15.5 | 2.06 | 5.9 | 4.876 | 6.199 | 10.563133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.985 | 2.925 | 1.49241 / 57.66 | element 1 |
| 2 | -50.324 | d2 | air | asphere |
| 3 | -9.721 | 1 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 7.328 | d4 | air |  |
| 5 | 5.813 | 10.5 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -11.558 | d6 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 8.8004E-05 | 1.1053E-06 | 1.0553E-08 |
| 3 | 0 | 1.2665E-03 | -4.5753E-05 | 1.0995E-06 |
| 5 | 0 | -1.0343E-03 | 3.2423E-05 | -1.4015E-06 |
| 6 | 0 | 5.91E-04 | 3.945E-05 | -1.063E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.25 | printed | lens table of Example 3 [Light Projection System] in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.25 | printed | lens table of Example 3 [Light Projection System] in text.md |
| f_3 | focal length | position 3 | 15.5 | mm | 0.25 | printed | lens table of Example 3 [Light Projection System] in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed indices are for the d line, the printed focal lengths for the 900 nm of the light
  source. With 1.48536 at 900 nm, as in Examples 1 and 2, and about 1.567 for the second plastic,
  the table gives 10.0, 12.5 and 15.5 mm. The tolerance is wide for that reason.
- The table runs from the far object to the light source (IRED), against the light.
- A6 of surface 2 is printed as +0.11053e-5 here and as -0.11053e-5 for the finder, which uses the
  same lens. Both are kept as printed.
