# Reproduction lens, 4 elements, 31.5 mm, f/5

- lens: US6507444B2/example-11
- source: US6507444B2
- example: Example 11, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.5
- f_number: 5
- half_field_deg: 29.25
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one surface whose curvature differs along and across the
line that is read. The focal length is 31.5 mm at f/5, with a half field of 29.25 degrees.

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

- Object at a distance of 198.742 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the
  paraxial image of the object.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 9.567 | 1.99 | 1.697 / 55.5 | element 1 |
| 2 | sphere | 23.97 | 1.55 | air |  |
| 3 | sphere | -66.875 | 1 | 1.699 / 30.1 | element 2 |
| 4 | sphere | 14.302 | 0.76 | air |  |
| 5 | sphere | infinity | 0.35 | air | stop |
| 6 | sphere | 18.337 | 7.82 | 1.786 / 44.2 | element 3 |
| 7 | toroid | y: -37.678, x: -37.678 | 4.03 | air | curvature changes along y |
| 8 | sphere | -6.795 | 2.41 | 1.689 / 31.1 | element 4 |
| 9 | sphere | -9.833 | 21.5952 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -3.513 | 1.655E-05 | -8.545E-08 | 6.197E-09 | -2.420E-10 |

Curvature across the long line of the image:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 7 | 1.191E-02 | -6.775E-04 | 1.404E-05 | 2.111E-07 | -1.027E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.5 | mm | 0.126 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program, the rotationally asymmetric surfaces by an AI from the text of
  the patent office.
- The patent gives the focal length for the e line (fe) and the index with three decimals, most
  likely at the d line. So the calculated focal length can differ by 0.3 %.
- Object distance: calculated from the printed magnification, -0.18898, like the distance of the
  image.
