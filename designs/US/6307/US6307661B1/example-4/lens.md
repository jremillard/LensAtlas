# Reproduction lens, 5 elements, 30.59 mm, f/5

- lens: US6307661B1/example-4
- source: US6307661B1
- example: Example 4, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.59
- f_number: 5
- half_field_deg: 30
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Color imaging reading apparatus". It
has 5 elements and one surface whose curvature differs along and across the line that is read. The
focal length is 30.59 mm at f/5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Toroid: both radii are equal at the center. In the YZ plane, along the line that is read, the
  profile is z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A4 y⁴ + A6 y⁶, with c = 1/radius. K is the
  usual conic constant (0 is a sphere).
- Across it (in x) the surface is a circle in the plane normal to that profile. Its radius changes
  with y: r(y) = r (1 + D2 y² + D4 y⁴ + … + D6 y⁶).

## System

- Object at a distance of 193.21 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 16.201 | 1.87 | 1.772 / 49.6 | element 1 |
| 2 | sphere | 35.993 | 1.26 | air |  |
| 3 | sphere | -46.836 | 2.3 | 1.64 / 34.5 | element 2 |
| 4 | sphere | 22.827 | 3.14 | air |  |
| 5 | sphere | infinity | 0 | air | stop |
| 6 | sphere | 18.418 | 6.27 | 1.772 / 49.6 | element 3 |
| 7 | sphere | -19.587 | 0.35 | air |  |
| 8 | sphere | -13.708 | 5.74 | 1.847 / 23.8 | element 4 |
| 9 | sphere | -18.096 | 7.31 | air |  |
| 10 | toroid | y: -11.562, x: -11.562 | 1 | 1.699 / 30.1 | element 5, curvature changes along y |
| 11 | sphere | -26.668 | 18.3866 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0.368 | -4.154E-06 | 5.351E-08 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 |
|---|---|---|---|
| 10 | -2.630E-03 | 2.820E-05 | -2.267E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.59 | mm | 0.122 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
- The formulas of the patent for the toroid are pictures and missing in the text. The text names the
  terms: ky, B4 to B10 along the main scanning direction, and the radius r0 (1 + D2 y² + …) across
  it.
