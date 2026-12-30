# Reproduction lens, 4 elements, 31.27 mm, f/5

- lens: US6307661B1/example-2
- source: US6307661B1
- example: Example 2, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.27
- f_number: 5
- half_field_deg: 29.45
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Color imaging reading apparatus". It
has 4 elements and one surface whose curvature differs along and across the line that is read. The
focal length is 31.27 mm at f/5, with a half field of 29.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Toroid: both radii are equal at the center. In the YZ plane, along the line that is read, the
  profile is z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A4 y⁴ + … + A10 y¹⁰, with c = 1/radius. K is
  the usual conic constant (0 is a sphere).
- Across it (in x) the surface is a circle in the plane normal to that profile. Its radius changes
  with y: r(y) = r (1 + D2 y² + D4 y⁴ + … + D8 y⁸).

## System

- Object at a distance of 196.682 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.221 | 1.93 | 1.6968 / 55.5 | element 1 |
| 2 | sphere | 29.134 | 1.1 | air |  |
| 3 | sphere | -53.817 | 2.29 | 1.69895 / 30.1 | element 2 |
| 4 | sphere | 17.605 | 1.08 | air |  |
| 5 | sphere | infinity | 0.72 | air | stop |
| 6 | sphere | 18.792 | 8 | 1.7859 / 44.2 | element 3 |
| 7 | sphere | -30.984 | 3.96 | air |  |
| 8 | sphere | -9.089 | 2.4 | 1.68893 / 31.1 | element 4 |
| 9 | toroid | y: -15.363, x: -15.363 | 21.9959 | air | curvature changes along y |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.162 | 3.485E-05 | -1.204E-07 | 6.437E-09 | -3.757E-11 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 |
|---|---|---|---|---|
| 9 | 4.301E-03 | -1.045E-04 | 6.336E-06 | -1.551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.27 | mm | 0.125 | printed | lens table of Example 2 in text.md |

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
