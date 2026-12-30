# Viewfinder eyepiece, 4 elements, 30.7 mm

- lens: US7940466B2/example-2
- source: US7940466B2
- example: Numerical Example 2, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.7
- f_number: not given
- half_field_deg: 15.835 to 17.51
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
| 1 | 30.7 | 15.835 | 1 | 6.66 | 21.1 | 1000 |
| 2 | 30.7 | 16.74 | -1 | 4.76 | 23 | -1000 |
| 3 | 30.7 | 17.51 | -3 | 3.06 | 24.7 | -333.333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.53 | 1.52542 / 55.78 | element 1 |
| 2 | 11.316 | 5.45 | air | asphere |
| 3 | -58.801 | 2 | 1.80518 / 25.42 | element 2 |
| 4 | 24.592 | 7.56 | 1.60311 / 60.64 | element 3 |
| 5 | -23.063 | 2 | air |  |
| 6 | 148.263 | 7.29 | 1.51633 / 64.14 | element 4 |
| 7 | -18.35 | d7 | air | to the eye |
| 8 | infinity | d8 | air | stop, the eye |

Materials are index / Abbe number.

| surface | K | A2 | A4 |
|---|---|---|---|
| 2 | 0 | -1.69E-02 | 7.12E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.7 | mm | 0.123 | printed | lens table of Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 30.7 | mm | 0.123 | printed | lens table of Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 30.7 | mm | 0.123 | printed | lens table of Numerical Example 2 in text.md |
| diopter_1 | convergence of the light at the eye | position 1 | 1 | 1/m | 0.1 | printed | lens table of Numerical Example 2 in text.md |
| diopter_2 | convergence of the light at the eye | position 2 | -1 | 1/m | 0.1 | printed | lens table of Numerical Example 2 in text.md |
| diopter_3 | convergence of the light at the eye | position 3 | -3 | 1/m | 0.1 | printed | lens table of Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 of the patent is the screen. It is left out here, so all surface numbers are one smaller
  than in the patent.
- The stop is the pupil of the eye. The patent defines the eye point with a virtual stop of 4 mm
  diameter.
- The table was read by an AI from the text of the patent and traced before it was taken.
