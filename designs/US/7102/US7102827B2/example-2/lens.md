# Eyepiece of a camera viewfinder with eyesight correction, 61.5 mm

- lens: US7102827B2/example-2
- source: US7102827B2
- example: Example 2, Table 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 60.413 to 62.753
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

| position | object distance | d1 | d3 | d5 |
|---|---|---|---|---|
| 1 | -333.3333333333 | 22.4 | 5.552 | 0.948 |
| 2 | -1000 | 24.4 | 3.442 | 3.058 |
| 3 | 1000 | 27 | 1.068 | 5.432 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | -18.9993 | 7.9 | 1.834810/42.72 |  |
| 3 | -33.6202 | d3 | air |  |
| 4 | 39.5164 | 7.8 | 1.524440/56.21 |  |
| 5 | -20.7635 | d5 | air | asphere |
| 6 | -68.2266 | 1.5 | 1.808090/22.76 |  |
| 7 | 261.0969 | 0.8 | air |  |
| 8 | infinity | 90.9857 | 1.516800/64.10 |  |
| 9 | infinity | 3.8078 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.2592 | -5.6323E-06 | 1.7977E-08 | 6.5009E-11 | -2.3708E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 62.753 | mm | 0.251 | printed | Table 2, text.md |
| f_2 | focal length | position 2 | 61.479 | mm | 0.246 | printed | Table 2, text.md |
| f_3 | focal length | position 3 | 60.413 | mm | 0.242 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image of the field is 34.8 mm in diameter (field number).
- Paraxial images behind the last surface: 3.81, 3.81, 3.80 mm; the screen is at 3.8078 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
