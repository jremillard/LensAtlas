# Reproduction lens, 4 elements, 31.29 mm, f/4.5

- lens: US6507444B2/example-9
- source: US6507444B2
- example: Example 9, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.29
- f_number: 4.5
- half_field_deg: 29.4
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and 2 surfaces whose curvature differs along and across the
line that is read. The focal length is 31.29 mm at f/4.5, with a half field of 29.4 degrees.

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

- Object at a distance of 191.838 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.379 | 1.94 | 1.697 / 55.5 | element 1 |
| 2 | sphere | 29.171 | 1.02 | air | |
| 3 | sphere | -54.162 | 2.56 | 1.699 / 30.1 | element 2 |
| 4 | sphere | 18.311 | 0.79 | air | |
| 5 | sphere | infinity | 0.77 | air | stop |
| 6 | sphere | 18.884 | 8.13 | 1.786 / 44.2 | element 3 |
| 7 | toroid | y: -31.726, x: -31.726 | 3.98 | air | curvature changes along y |
| 8 | sphere | -9.155 | 2.37 | 1.699 / 30.1 | element 4 |
| 9 | toroid | y: -14.823, x: -14.823 | 21.4087 | air | curvature changes along y |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.4445 | 2.456E-06 | 6.119E-08 | 0 | 0 |
| 9 | -0.0516 | 3.195E-05 | 8.106E-08 | 2.901E-09 | -1.453E-11 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 7 | -1.507E-03 | 9.764E-05 | -3.676E-06 | 0 | 0 |
| 9 | 4.487E-03 | -1.035E-04 | 6.323E-06 | -1.565E-07 | 1.388E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.29 | mm | 0.125 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surfaces 7 and 9 have a curvature across the long line of the image that changes along it. A
  program had taken the value A of a condition for K; an AI read them again.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 30.5867). The
  patent means something else, or a number of the table is misprinted. All numbers are as in the
  text of the patent office.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
