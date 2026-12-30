# Eyepiece of a camera viewfinder with eyesight correction, 56.6 mm

- lens: US7102827B2/example-3
- source: US7102827B2
- example: Example 3, Table 3, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 56.889 to 56.722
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
| 1 | -333.3333333333 | 22.4 | 5.5 | 1 |
| 2 | -1000 | 24.4 | 3.47 | 3.03 |
| 3 | 1000 | 27 | 1 | 5.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | -18.9993 | 6.8 | 1.834000/37.17 |  |
| 3 | -39.4528 | d3 | air |  |
| 4 | 31.2846 | 8 | 1.524440/56.21 | asphere |
| 5 | -18.7913 | d5 | air | asphere |
| 6 | -69.966 | 2.4 | 1.808090/22.76 |  |
| 7 | 180.0478 | 0.8 | air |  |
| 8 | infinity | 90.9857 | 1.695000/42.16 |  |
| 9 | infinity | 3.8067 | air |  |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 4 | -1.0829 | -2.2709E-09 | 1.8827E-12 | -6.6435E-14 |
| 5 | -0.6835 | 1.1641E-08 | -1.5352E-11 | -1.3092E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.722 | mm | 0.227 | printed | Table 3, text.md |
| f_2 | focal length | position 2 | 56.585 | mm | 0.226 | printed | Table 3, text.md |
| f_3 | focal length | position 3 | 56.889 | mm | 0.228 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image of the field is 31.0 mm in diameter (field number).
- Paraxial images behind the last surface: 3.81, 3.80, 3.80 mm; the screen is at 3.8067 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
