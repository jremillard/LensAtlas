# Reproduction lens, 5 elements, 31.51 mm, f/5

- lens: US6507444B2/example-5
- source: US6507444B2
- example: Example 5, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.51
- f_number: 5
- half_field_deg: 29.25
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and one surface whose curvature differs along and across the
line that is read. The focal length is 31.51 mm at f/5, with a half field of 29.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Toroid: both radii are equal at the center. In the YZ plane, along the line that is read, the profile
  is z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A4 y⁴ + … + A10 y¹⁰, with c = 1/radius. K is the usual
  conic constant (0 is a sphere).
- Across it (in x) the surface is a circle in the plane normal to that profile. Its radius changes with
  y: r(y) = r (1 + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ + D10 y¹⁰).

## System

- Object at a distance of 196.575 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.557 | 3.58 | 1.652 / 58.6 | element 1 |
| 2 | sphere | 18.751 | 0.72 | air |  |
| 3 | sphere | -27.236 | 1.5 | 1.72 / 34.7 | element 2 |
| 4 | sphere | 40.601 | 0.19 | air |  |
| 5 | sphere | infinity | 0.71 | air | stop |
| 6 | sphere | 23.6 | 2.4 | 1.755 / 52.3 | element 3 |
| 7 | sphere | -17.223 | 0.27 | air |  |
| 8 | sphere | -13.331 | 2.97 | 1.755 / 27.5 | element 4 |
| 9 | sphere | -16.817 | 5.68 | air |  |
| 10 | sphere | -8.033 | 1 | 1.648 / 33.8 | element 5 |
| 11 | toroid | y: -10.513, x: -10.513 | 24.2953 | air | curvature changes along y |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.4959 | -2.480E-05 | -1.387E-07 | 3.712E-10 | 0 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 11 | 2.498E-03 | -4.550E-06 | -2.798E-07 | 1.576E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.51 | mm | 0.126 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
