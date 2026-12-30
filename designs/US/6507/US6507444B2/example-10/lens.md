# Reproduction lens, 4 elements, 31.41 mm, f/5

- lens: US6507444B2/example-10
- source: US6507444B2
- example: Example 10, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.41
- f_number: 5
- half_field_deg: 29.3
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one surface whose curvature differs along and across the
line that is read. The focal length is 31.41 mm at f/5, with a half field of 29.3 degrees.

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

- Object at a distance of 197.397 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 10.643 | 2.97 | 1.697 / 55.8 | element 1 |
| 2 | sphere | 27.483 | 0.98 | air |  |
| 3 | sphere | -56.028 | 1.02 | 1.699 / 30.1 | element 2 |
| 4 | sphere | 16.202 | 0.76 | air |  |
| 5 | sphere | infinity | 0.64 | air | stop |
| 6 | sphere | 21.001 | 7.98 | 1.786 / 44.2 | element 3 |
| 7 | sphere | -28.833 | 3.53 | air |  |
| 8 | toroid | y: -8.8, x: -8.8 | 2.4 | 1.689 / 31.1 | element 4, curvature changes along y |
| 9 | sphere | -13.655 | 22.5719 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.03384 | -4.253E-05 | -3.644E-07 | -7.350E-09 | -1.898E-10 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 8 | -3.132E-03 | 3.611E-05 | 1.896E-07 | 1.458E-08 | -4.639E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.41 | mm | 0.126 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
