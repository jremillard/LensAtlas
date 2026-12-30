# Viewfinder eyepiece, 4 elements, 43.4 mm

- lens: US7605983B2/example-1
- source: US7605983B2
- example: Numerical Example 1, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 42.9868 to 43.9064
- f_number: not given
- half_field_deg: 14.27765 to 14.0005
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus from a patent on viewing optical systems, for the viewfinder of a single-lens
reflex camera. It looks at the focusing screen through the roof prism. The middle lens moves to set
the dioptre. It has 4 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.9 from surface 1.
- Stop: surface 10, diameter 8.
- Field: object heights up to 11.
- Image plane: the lens makes a far virtual image for the eye. It lies 1000 mm divided by the
  dioptre setting behind the eye, so in front of the eye for negative settings.

| position | focal length | half field (deg) | dioptre | d4 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 42.9868 | 14.27765 | 1 | 4.22823 | 0.97177 | 1000 |
| 2 | 43.4294 | 14.49375 | -1 | 2.61562 | 2.58438 | -1000 |
| 3 | 43.9064 | 14.0005 | -3 | 0.991 | 4.209 | -333.333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 85 | 1.58313 / 59.38 | prism, unfolded |
| 2 | infinity | 0.8 | air |  |
| 3 | 125.21 | 1.8 | 1.58423 / 30.49 | element 1 |
| 4 | 42.6776 | d4 | air |  |
| 5 | 24.8349 | 7.3 | 1.52542 / 55.78 | element 2, asphere |
| 6 | -65.978 | d6 | air | asphere |
| 7 | 19.65 | 6.7 | 1.7725 / 49.6 | element 3 |
| 8 | 34.06 | 6.8 | 1.78472 / 25.68 | element 4 |
| 9 | 11.423 | 19 | air | to the eye |
| 10 | infinity | d10 | air | stop, the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 1.98 | -4.9135E-06 | -5.9E-09 |
| 6 | -0.147 | -1.1114E-05 | -8.39E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.9868 | mm | 0.172 | printed | lens table of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 43.4294 | mm | 0.174 | printed | lens table of Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 43.9064 | mm | 0.176 | printed | lens table of Numerical Example 1 in text.md |
| diopter_1 | convergence of the light at the eye | position 1 | 1 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |
| diopter_2 | convergence of the light at the eye | position 2 | -1 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |
| diopter_3 | convergence of the light at the eye | position 3 | -3 | 1/m | 0.1 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism is unfolded into a glass plate, as in the table of the patent.
- The patent names surface 4 aspheric but prints no terms for it. With a sphere the printed focal
  lengths and dioptres follow.
- The stop is the pupil of the eye. The patent prints a pupil diameter of 8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
