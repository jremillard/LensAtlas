# Endoscope objective, 5 elements, 0.95018 mm, f/4.19

- lens: US6558316B2/embodiment-4
- source: US6558316B2
- example: Embodiment 4 (Table 4) in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.95018
- f_number: 4.19
- half_field_deg: 66.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope optical system
including composition having durability to a sterilization treatment". It has 5 elements with
spherical surfaces only. The focal length is 0.95018 mm at f/4.19, with a half field of 66.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 14.3 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.95 / 30 | element 1 |
| 2 | 0.7412 | 0.41 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.0589 | air |  |
| 5 | 3.163 | 1.356 | 1.8061 / 40.92 | element 2 |
| 6 | -1.662 | 0.2545 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | infinity | 1 | 1.494 / 75 |  |
| 9 | infinity | 0.0687 | air |  |
| 10 | 2.2215 | 1.16 | 1.72916 / 54.68 | element 3 |
| 11 | -1.232 | 0.2187 | 1.92286 / 18.9 | element 4 |
| 12 | infinity | 0.4787 | air |  |
| 13 | 2.9114 | 0.8 | 1.51633 / 64.14 | element 5 |
| 14 | infinity | 0.01 | 1.51 / 63 |  |
| 15 | infinity | 0.4 | 1.6109 / 50.2 |  |
| 16 | infinity | 0.01 | 1.52 / 63 |  |
| 17 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95018 | mm | 0.0038 | printed | Embodiment 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance and the image distance are printed. The paraxial image of the object is at
  0.0199.
- The first lens is made of an optical glass for which the patent prints a recipe; it withstands
  steam sterilization.
- The table was read by an AI from the text of the patent and traced before it was taken.
