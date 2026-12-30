# Telephoto lens for a simple two-lens camera, f 256.2 mm, F/25.5

- lens: US5960218A/table-5
- source: US5960218A
- example: Table 5 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 256.1995
- f_number: 25.48
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens of an acrylic and a styrene element, for a cheap film camera with a wide-angle and
a telephoto lens side by side. Mirrors fold the long path of the telephoto lens.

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
- F-number 25.48 (printed).
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.03791292 | 2.5 | 1.49175 / 57.4 | asphere |
| 2 | -59.0610373 | 0 | air |  |
| 3 | infinity | 26.42836767 | air | aperture stop |
| 4 | -1007.38993765 | 5.70621486 | 1.59048 / 30.9 | asphere |
| 5 | 25.42267785 | 134.7 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -10.3319 |
| 4 | -192850 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 256.1995 | mm | 1.02 | printed | Table 5 in text.md |
| length | length from the first lens to the last mirror surface, 16.6 mm before the film |  | 152.7346 | mm | 0.01 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height of 21 mm is printed in Tables 6 and 7 (GIH) and fits 35 mm film.
- The patent folds the light with mirrors. They are left out here and their distances are added up;
  the light path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
