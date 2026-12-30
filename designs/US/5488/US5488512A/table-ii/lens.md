# Microscope eyepiece with one asphere, 3 elements, 54 degrees, f/4

- lens: US5488512A/table-ii
- source: US5488512A
- example: Table II
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-field microscope eyepiece by Carl Zeiss. A lens with one aspheric surface does nearly all of
the work. The cemented pair behind it is flat on both sides, has almost no power and only corrects
the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.92 | air | eye |
| 2 | 1.38717 | 0.412 | 1.51680 / 64.17 | element 1 |
| 3 | -0.76153 | 0.004 | air | asphere |
| 4 | infinity | 0.348 | 1.80318 / 46.38 | element 2 |
| 5 | -0.87229 | 0.072 | 1.80518 / 25.39 | element 3 |
| 6 | infinity | 0.68 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.34742E-01 | 5.0452E-02 | 1.57159E-01 | -3.84227E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.02 | printed | table II |
| bf | distance from the last surface to the image |  | 0.68 | mm | 0.01 | printed | table II, d_6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point, at the printed distance d_1.
- The patent makes it 25 mm long for a magnification of 10 times and a picture 25 mm wide.
- The focal length comes out at 1.0195 in both tables of the patent, so the unit of the tables is a
  little smaller than the focal length. The image distance agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
