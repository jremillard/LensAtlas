# Viewfinder eyepiece, 4 elements, 22.1 mm

- lens: US7940466B2/example-1
- source: US7940466B2
- example: Numerical Example 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 22.1
- f_number: not given
- half_field_deg: 21.775 to 22.35
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus from the patent "Viewing optical system and imaging apparatus using the
same", for looking at the small screen of a camera. The eye position (dioptre) is set by moving the
eyepiece. It has 4 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8, diameter 4.
- Field: object heights up to 8.88.
- Image plane: the lens makes a far virtual image for the eye. It lies 1000 mm divided by the
  dioptre setting behind the eye, so in front of the eye for negative settings.

| position | focal length | half field (deg) | dioptre | object distance | d7 | d8 |
|---|---|---|---|---|---|---|
| 1 | 22.1 | 21.775 | 1 | 5.88 | 22 | 1000 |
| 2 | 22.1 | 22.095 | -1 | 4.88 | 23 | -1000 |
| 3 | 22.1 | 22.35 | -3 | 3.88 | 24 | -333.333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.52542 / 55.78 | element 1 |
| 2 | 17.872 | 4.04 | air | asphere |
| 3 | -17.09 | 2.14 | 1.80518 / 25.42 | element 2 |
| 4 | 26.464 | 10.12 | 1.83481 / 42.71 | element 3 |
| 5 | -22.094 | 2 | air |  |
| 6 | 46.257 | 6.24 | 1.64000 / 60.08 | element 4 |
| 7 | -40.996 | d7 | air | to the eye |
| 8 | infinity | d8 | air | stop, the eye |

Materials are index / Abbe number.

| surface | K | A2 | A4 |
|---|---|---|---|
| 2 | 0 | -4.26E-02 | 1.63E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.1 | mm | 0.0884 | printed | lens table of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 22.1 | mm | 0.0884 | printed | lens table of Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 22.1 | mm | 0.0884 | printed | lens table of Numerical Example 1 in text.md |
| diopter_1 | convergence of the light at the eye | position 1 | 1 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |
| diopter_2 | convergence of the light at the eye | position 2 | -1 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |
| diopter_3 | convergence of the light at the eye | position 3 | -3 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 of the patent is the screen. It is left out here, so all surface numbers are one smaller
  than in the patent.
- The stop is the pupil of the eye. The patent defines the eye point with a virtual stop of 4 mm
  diameter.
- The table was read by an AI from the text of the patent and traced before it was taken.
