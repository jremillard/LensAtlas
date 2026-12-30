# Germanium lens for thermal cameras, 3 elements, 52 mm, f/1

- lens: US6236501B1/table-1
- source: US6236501B1
- example: TABLE I in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52
- f_number: 1
- half_field_deg: 10
- wavelength_um: 10.0
- reading: AI

## Description

A light, fast lens for a thermal camera (8 to 12 um) by Pilkington. All three lenses are germanium
and weigh about 70 g together. The last one, close to the picture, makes the picture flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 um. It is the known index of germanium, not printed in the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74 | 3.8 | 4.0032 | element 1, germanium |
| 2 | 97.8300320589 | 43.4 | air | asphere |
| 3 | 101.4000302172 | 3.5 | 4.0032 | element 2, germanium, asphere |
| 4 | 362.4 | 17.5 | air |  |
| 5 | -32.8 | 1.5 | 4.0032 | element 3, germanium |
| 6 | -43.5 | 4.003693 | air | to the image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.04E-07 | 1.71E-11 | 7.8E-14 |
| 3 | 0 | 1.71E-07 | 2.03E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52 | mm | 0.5 | printed | text.md, paragraph (5), "about 52 mm" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvatures of the aspheric surfaces, 0.01022181 and 0.00986193. The radii of
  surfaces 2 and 3 are calculated from them.
- The patent prints 4.98 mm from the last lens to the picture. In between stands the window of the
  detector, but its thickness and material are not in the table. Without a window the picture is
  4.00 mm behind the lens. A window that moves the picture by 1 mm fits, for example 1.3 mm of
  germanium. It is left out here.
- The picture field is 16 by 12 degrees. The corner is 10 degrees from the middle.
- Free diameters of the surfaces 1 to 6: 51.8, 51.0, 44.0, 43.5, 21.5 and 22.0 mm.
- Lens 2 moves along the axis to focus and to balance changes of the temperature.
- The table was read by an AI from the text of the patent and traced before it was taken.
