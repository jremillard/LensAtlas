# Eyepiece for a night vision image tube, 27 mm, F/1.8

- lens: US6414798B1/embodiment-3
- source: US6414798B1
- example: Embodiment 3, table 3
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.0
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece to look at the small curved screen of an image intensifier or display. One surface has a
diffraction pattern that corrects the colors, and one is aspheric. The pupil of 15 mm is large, so
the eye may move while walking or driving. The screen is a hollow bowl with the radius 30 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + … in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: 25 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 9, sphere with the radius -30.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 7.618 | 1.59220/61.5 |  |
| 2 | 243.077 | 3 | air | diffractive |
| 3 | 42.55 | 3.078 | 1.50000/64.7 | asphere |
| 4 | 66.003 | 1.5 | air |  |
| 5 | 62.115 | 3 | 1.85000/22.5 |  |
| 6 | 20.403 | 0.81 | air |  |
| 7 | 22.793 | 9.99 | 1.54730/63.2 |  |
| 8 | -23.817 | 11.765 | air |  |
| 9 | -30 |  |  | screen of the image tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.081048E-05 | -1.457373E-08 | -4.184304E-10 | 1.507072E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 2 | -1.2926427E-04 | -2.8703434E-07 | 3.1330933E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | table 5 |

## Printed but not compared

- Focal lengths of the two groups and of the negative lenses. See [text.md](../text.md).

## Notes

- The patent gives the phase as P_2 Y² + P_4 Y⁴ + …, "times the wavelength". The printed focal
  length only comes out if the sum is a phase in radians, so C2 = P_2 × 0.0005876 / 2π and so on.
- The printed K of 1 is 1+K, so the base is a sphere.
- Aperture: F-number 1.8 and a pupil of 15 mm are printed for all four.
- The table runs from the eye to the display. The real light runs the other way.
- The table was read by an AI from the text of the patent and traced before it was taken.
