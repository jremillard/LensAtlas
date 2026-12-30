# Eyepiece of a camera viewfinder with eyesight correction, 64.4 mm

- lens: US7102827B2/example-1
- source: US7102827B2
- example: Example 1, Table 1, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 62.579 to 66.392
- wavelength_um: 0.5876
- reading: AI

## Description

A large eyepiece for a single-lens reflex camera, by Nikon, made for a pupil of 18 mm so that the
eye need not be centered. Moving the middle lens adapts it to the eyesight of the user from -3 to +1
diopters. The table runs from the eye to the focusing screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object distance stands for the eyesight: 333.3 mm in front of the pupil is -3 diopters, a
  negative distance is light that runs together (+1 diopter).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1, the pupil of the eye.
- Aperture: 18 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the focusing screen at the printed distance, the last thickness.

| position | object distance | d3 | d5 |
|---|---|---|---|
| 1 | -333.3333333333 | 5.5 | 1 |
| 2 | -1000 | 3.36 | 3.14 |
| 3 | 1000 | 1 | 5.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26 | air |  |
| 2 | -18.9983 | 6.8 | 1.772500/49.61 |  |
| 3 | -31.6613 | d3 | air |  |
| 4 | 42.2259 | 7.8 | 1.524440/56.21 |  |
| 5 | -20.8565 | d5 | air | asphere |
| 6 | -52.8638 | 2.6 | 1.846660/23.78 |  |
| 7 | -1344.295 | 0.6 | air |  |
| 8 | infinity | 90.9857 | 1.516800/64.10 |  |
| 9 | infinity | 3.8344 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 5 | -0.6378 | 1.8248E-08 | -4.5276E-11 | 4.9307E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.392 | mm | 0.266 | printed | Table 1, text.md |
| f_2 | focal length | position 2 | 64.378 | mm | 0.258 | printed | Table 1, text.md |
| f_3 | focal length | position 3 | 62.579 | mm | 0.25 | printed | Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image of the field is 31.4 mm in diameter (field number).
- Paraxial images behind the last surface: 3.72, 3.81, 3.81 mm; the screen is at 3.8344 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
