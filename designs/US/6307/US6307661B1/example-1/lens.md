# Reproduction lens, 4 elements, 28.94 mm, f/5

- lens: US6307661B1/example-1
- source: US6307661B1
- example: Example 1, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.94
- f_number: 5
- half_field_deg: 28.55
- magnification: -0.165
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Color imaging reading apparatus". It
has 4 elements, an aspheric surface and one surface whose curvature differs along and across the line
that is read. The focal length is 28.94 mm at f/5, with a half field of 28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: both radii are equal at the center. In the YZ plane, along the line that is read, the
  profile is z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A4 y⁴ + … + A10 y¹⁰, with c = 1/radius. K is
  the usual conic constant (0 is a sphere).
- Across it (in x) the surface is a circle in the plane normal to that profile. Its radius changes
  with y: r(y) = r (1 + D2 y² + D4 y⁴ + … + D10 y¹⁰).

## System

- Object at a distance of 203.474 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 9.798 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | sphere | 32.531 | 1.43 | air |  |
| 3 | sphere | -83.772 | 1 | 1.72151 / 29.2 | element 2 |
| 4 | sphere | 11.75 | 0.66 | air |  |
| 5 | sphere | infinity | 0.95 | air | stop |
| 6 | sphere | 24.462 | 6.66 | 1.7725 / 49.6 | element 3 |
| 7 | sphere | -33.061 | 4.9 | air |  |
| 8 | even asphere | -6.567 | 1.14 | 1.53041 / 55.5 | element 4 |
| 9 | toroid | y: -8.085, x: -8.085 | 19.3872 | air | curvature changes along y |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.216 | -9.555E-05 | -1.765E-06 | 3.462E-08 | -5.333E-10 |
| 9 | -0.1379 | -2.592E-05 | -1.313E-07 | 7.835E-09 | 1.952E-10 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 9 | 1.602E-03 | -4.808E-05 | 2.895E-06 | -6.418E-08 | 4.471E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.94 | mm | 0.116 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.165, like the distance of the
  image.
- The formulas of the patent for the toroid are pictures and missing in the text. The text names the
  terms: ky, B4 to B10 along the main scanning direction, and the radius r0 (1 + D2 y² + …) across
  it.
