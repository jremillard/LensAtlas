# Reproduction lens, 3 elements, 100 mm, f/5.5

- lens: US6018410A/table-5
- source: US6018410A
- example: Table 5 in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.5
- half_field_deg: 18.8
- magnification: -0.09449
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fuji Photo Optical for reading documents and film onto a line sensor. It is a triplet: a
thick meniscus, a concave lens and a convex lens. The focal length is 100 mm at f/5.5, with a half
field of 18.8 degrees, and the picture is about ten times smaller than the page.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1150.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.865 | 10.788 | 1.713 / 53.9 | element 1 |
| 2 | 36.62 | 1.889 | air |  |
| 3 | -45.612 | 2.313 | 1.64769 / 33.9 | element 2 |
| 4 | 31.543 | 0.983 | air |  |
| 5 | 45.381 | 7.758 | 1.80325 / 46.7 | element 3 |
| 6 | -45.381 | 96.9987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.6 | printed | Table 5 in text.md |
| m | magnification | object at the given distance | -0.09449 |  | 0.0002 | printed | Table 6 in text.md |
| f1_ratio | focal length of lens 1 (surfaces 1 to 2) |  | 121.1 | mm | 0.6 | printed | Table 6 in text.md, f_1 for f = 100 |
| f2 | focal length of lens 2 (surfaces 3 to 4) |  | -28.5 | mm | 0.15 | printed | Table 6 in text.md, f_2 for f = 100 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification, -0.09449, and no object distance. The object distance was
  calculated from it.
- The aberration curves of the patent include a glass plate of 11.7 mm in front of the lens and one
  of 2.55 mm behind it. They are not in the table and are left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
