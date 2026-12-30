# Endoscope objective, 4 elements, 0.60956 mm, f/3.338

- lens: US6558316B2/embodiment-3
- source: US6558316B2
- example: Embodiment 3 (Table 3) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.60956
- f_number: 3.338
- half_field_deg: 55.15
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope optical system
including composition having durability to a sterilization treatment". It has 4 elements with
spherical surfaces only. The focal length is 0.60956 mm at f/3.338, with a half field of 55.15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.95 / 30 | element 1 |
| 2 | 0.4918 | 0.284 | air |  |
| 3 | infinity | 0.62 | 1.514 / 75 |  |
| 4 | infinity | 0.067 | air |  |
| 5 | 1.6264 | 0.8858 | 1.7725 / 49.6 | element 2 |
| 6 | -1.2395 | 0.03 | air |  |
| 7 | infinity | 0.06 | air | stop |
| 8 | 1.1794 | 0.7424 | 1.51633 / 64.14 | element 3 |
| 9 | -0.7151 | 0.2064 | 1.84666 / 23.78 | element 4 |
| 10 | -6.7749 | 0.3808 | air |  |
| 11 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.01 | 1.51 / 64.14 |  |
| 13 | infinity | 0.4 | 1.52 / 64.14 |  |
| 14 | infinity | 0.034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.60956 | mm | 0.00244 | printed | Embodiment 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance and the image distance are printed. The paraxial image of the object is at
  0.0339.
- The first lens is made of an optical glass for which the patent prints a recipe; it withstands
  steam sterilization.
- The table was read by an AI from the text of the patent and traced before it was taken.
