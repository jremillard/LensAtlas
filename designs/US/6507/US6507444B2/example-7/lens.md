# Reproduction lens, 5 elements, 30.34 mm, f/5.6

- lens: US6507444B2/example-7
- source: US6507444B2
- example: Example 7, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.34
- f_number: 5.6
- half_field_deg: 30.2
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and one surface whose curvature differs along and across the
line that is read. The focal length is 30.34 mm at f/5.6, with a half field of 30.2 degrees.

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

- Object at a distance of 196.597 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.551 | 1.54 | 1.729 / 54.7 | element 1 |
| 2 | sphere | 22.296 | 0.81 | air |  |
| 3 | toroid | y: -35.874, x: -35.874 | 1.75 | 1.689 / 31.1 | element 2, curvature changes along y |
| 4 | sphere | 24.514 | 1.71 | air |  |
| 5 | sphere | infinity | 0.27 | air | stop |
| 6 | sphere | 18.113 | 5.72 | 1.772 / 49.6 | element 3 |
| 7 | sphere | -18.293 | 0.59 | air |  |
| 8 | sphere | -10.575 | 3.46 | 1.755 / 27.5 | element 4 |
| 9 | sphere | -12.413 | 6.1 | air |  |
| 10 | sphere | -8.35 | 1.07 | 1.603 / 38 | element 5 |
| 11 | sphere | -24.38 | 18.9151 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.625 | -6.438E-06 | 1.300E-06 | -4.079E-08 | 8.179E-11 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | -6.969E-03 | 4.244E-03 | -7.945E-04 | 6.332E-05 | -1.803E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.34 | mm | 0.121 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
