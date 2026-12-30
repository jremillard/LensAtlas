# Telephoto lens for a simple two-lens camera, f 140.4 mm, F/14.0

- lens: US5960218A/table-2
- source: US5960218A
- example: Table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.3967
- f_number: 13.96
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens of two plastic elements, for a cheap film camera with a wide-angle and a telephoto
lens side by side. Mirrors fold the long path of the telephoto lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength; the Abbe numbers (57.4 for acrylic, 30.9 for
  styrene) are usual values and not from the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18288 from surface 1.
- Stop: surface 3.
- F-number 13.96 (printed).
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.96647746 | 2.5 | 1.49175 / 57.4 |  |
| 2 | 100.98642275 | 0 | air |  |
| 3 | infinity | 27.4 | air | aperture stop |
| 4 | 47.68758142 | 1.6 | 1.49175 / 57.4 | asphere |
| 5 | 120.13184415 | 134.7 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -3.22917 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.3967 | mm | 0.562 | printed | Table 2 in text.md |
| length | length from the first lens to the last mirror surface, 16.6 mm before the film |  | 149.6 | mm | 0.01 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind r7 is printed with a comma, "9,7000000".
- The image height of 21 mm is printed in Tables 6 and 7 (GIH) and fits 35 mm film.
- The patent folds the light with mirrors. They are left out here and their distances are added up;
  the light path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
