# Reproduction lens, 4 elements, 30.97 mm, f/5.6

- lens: US6507444B2/example-12
- source: US6507444B2
- example: Example 12, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.97
- f_number: 5.6
- half_field_deg: 29.65
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one surface whose curvature differs along and across the
line that is read. The focal length is 30.97 mm at f/5.6, with a half field of 29.65 degrees.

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

- Object at a distance of 198.999 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.348 | 2.02 | 1.729 / 54.7 | element 1 |
| 2 | sphere | 60.704 | 0.66 | air |  |
| 3 | toroid | y: -50.304, x: -50.304 | 1 | 1.689 / 31.1 | element 2, curvature changes along y |
| 4 | sphere | 13.832 | 2.46 | air |  |
| 5 | sphere | infinity | 0.22 | air | stop |
| 6 | sphere | 24.031 | 8 | 1.786 / 44.2 | element 3 |
| 7 | sphere | -31.822 | 8.8 | air |  |
| 8 | sphere | -9.106 | 2.63 | 1.689 / 31.1 | element 4 |
| 9 | sphere | -15.804 | 16.1019 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.32 | -3.132E-05 | 3.390E-06 | 1.568E-07 | 2.879E-09 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 3 | -2.491E-02 | 8.556E-03 | -1.189E-03 | 7.284E-05 | -1.603E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.97 | mm | 0.124 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- The text of the patent prints D5 for the fourth term of the radius. It is read as D8.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
