# Endoscope objective, 4 elements, 0.57631 mm, f/4.992

- lens: US6558316B2/embodiment-2
- source: US6558316B2
- example: Embodiment 2 (Table 2) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.57631
- f_number: 4.992
- half_field_deg: 56.1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope optical system
including composition having durability to a sterilization treatment". It has 4 elements with
spherical surfaces only. The focal length is 0.57631 mm at f/4.992, with a half field of 56.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.9 / 35 | element 1 |
| 2 | 0.4939 | 0.2477 | air |  |
| 3 | infinity | 0.5 | 1.494 / 75 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | 1.8448 | 0.9078 | 1.816 / 46.62 | element 2 |
| 6 | -1.1932 | 0.03 | air |  |
| 7 | infinity | 0.06 | air | stop |
| 8 | infinity | 0.5 | 1.494 / 75 |  |
| 9 | infinity | 0.03 | air |  |
| 10 | 1.0192 | 0.6014 | 1.51633 / 64.14 | element 3 |
| 11 | -0.6831 | 0.2 | 1.92286 / 18.9 | element 4 |
| 12 | -1.9523 | 0.2131 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.01 | 1.51 / 64.14 |  |
| 15 | infinity | 0.4 | 1.52 / 64.14 |  |
| 16 | infinity | 0.01 | 1.56 / 64.14 |  |
| 17 | infinity | 0.019 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.57631 | mm | 0.00231 | printed | Embodiment 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance and the image distance are printed. The paraxial image of the object is at
  0.0190.
- The first lens is made of an optical glass for which the patent prints a recipe; it withstands
  steam sterilization.
- The table was read by an AI from the text of the patent and traced before it was taken.
