# Projection lens, 5 elements, 1 mm, f/1.3

- lens: US3951524A/embodiment-iv
- source: US3951524A
- example: Table IV (Embodiment IV) in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for motion
picture projector". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/1.3, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.904846 | 0.157 | 1.744 / 44.9 | element 1 |
| 2 | 7.32215 | 0.21447 | air |  |
| 3 | -0.905002 | 0.4794 | 1.76182 / 26.5 | element 2 |
| 4 | 0.978981 | 0.0157 | air |  |
| 5 | 1.22224 | 0.203 | 1.744 / 44.9 | element 3 |
| 6 | -0.817508 | 0.0117 | air |  |
| 7 | 0.682305 | 0.3945 | 1.6968 / 55.6 | element 4 |
| 8 | 1.56265 | 0.0782 | air |  |
| 9 | -1.71871 | 0.0636 | 1.74077 / 27.7 | element 5 |
| 10 | 2.33964 | 0.2871849 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment iv in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 3 is printed as 0.905002 and taken as -0.905002, as in
  the other embodiments. The claim calls this lens biconcave.
- The radius of surface 4 is printed as 0.98981 in table IV and as 0.978981 in claim 4. The claim is
  used: the focal length is then 1.0007, with the other number 0.9934.
- All lengths are given for a focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
