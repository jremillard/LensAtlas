# Reproduction lens, 5 elements, 28.61 mm, f/3.5

- lens: US6507444B2/example-4
- source: US6507444B2
- example: Example 4, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.61
- f_number: 3.5
- half_field_deg: 28.85
- magnification: -0.16535
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and 2 surfaces whose curvature differs along and across the
line that is read. The focal length is 28.61 mm at f/3.5, with a half field of 28.85 degrees.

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

- Object at a distance of 199.362 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 10.811 | 2.47 | 1.697 / 55.5 | element 1 |
| 2 | sphere | 15.585 | 1.39 | air |  |
| 3 | sphere | -37.827 | 2.34 | 1.689 / 31.1 | element 2 |
| 4 | sphere | 52.488 | 0.89 | air |  |
| 5 | sphere | infinity | 0.33 | air | stop |
| 6 | sphere | 18.157 | 6.96 | 1.788 / 47.4 | element 3 |
| 7 | sphere | -20.463 | 0.71 | air |  |
| 8 | sphere | -11.608 | 2.76 | 1.847 / 23.8 | element 4 |
| 9 | sphere | -16.636 | 3.89 | air |  |
| 10 | toroid | y: -10.263, x: -10.263 | 2.13 | 1.603 / 38 | element 5, curvature changes along y |
| 11 | toroid | y: -16.271, x: -16.271 | 18.0644 | air | curvature changes along y |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.01076 | 2.822E-05 | -1.898E-07 | -1.436E-09 | 0 |
| 11 | -4.003 | -5.314E-05 | 6.442E-07 | -4.289E-09 | 1.971E-11 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 10 | 1.547E-03 | -2.931E-05 | -4.305E-07 | 2.903E-08 | 0 |
| 11 | 7.122E-03 | 2.006E-05 | -3.860E-07 | -7.017E-09 | 4.436E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.61 | mm | 0.114 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- Object distance: calculated from the printed magnification, -0.16535, like the distance of the
  image.
