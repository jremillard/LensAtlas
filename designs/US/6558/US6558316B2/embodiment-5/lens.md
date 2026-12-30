# Endoscope objective, 4 elements, 1.16211 mm, f/12.523

- lens: US6558316B2/embodiment-5
- source: US6558316B2
- example: Embodiment 5 (Table 5) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.16211
- f_number: 12.523
- half_field_deg: 57.35
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope optical system
including composition having durability to a sterilization treatment". It has 4 elements with
spherical surfaces only. The focal length is 1.16211 mm at f/12.523, with a half field of 57.35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 13 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.9 / 35 | element 1 |
| 2 | 0.874 | 0.33 | air |  |
| 3 | infinity | 0.31 | 1.514 / 75 |  |
| 4 | infinity | 0.09 | air |  |
| 5 | 1.392 | 0.68 | 1.84666 / 23.78 | element 2 |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.31 | 1.514 / 75 |  |
| 8 | infinity | 0.03 | air | stop |
| 9 | infinity | 0.45 | 1.72916 / 54.68 | element 3 |
| 10 | -2.942 | 0.12 | air |  |
| 11 | infinity | 0.65 | 1.51633 / 64.14 | element 4 |
| 12 | -1.581 | 0.45 | air |  |
| 13 | infinity | 1.15 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.01 | 1.51 / 64.1 |  |
| 15 | infinity | 0.8 | 1.52 / 64.1 |  |
| 16 | infinity | 0.01 | 1.56 / 64.1 |  |
| 17 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16211 | mm | 0.00465 | printed | Embodiment 5 (Table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance and the image distance are printed. The paraxial image of the object is at
  0.0501.
- The first lens is made of an optical glass for which the patent prints a recipe; it withstands
  steam sterilization.
- The table was read by an AI from the text of the patent and traced before it was taken.
