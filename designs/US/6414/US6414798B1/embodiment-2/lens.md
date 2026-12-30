# Eyepiece for a night vision image tube, 27 mm, F/1.8

- lens: US6414798B1/embodiment-2
- source: US6414798B1
- example: Embodiment 2, table 2
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.99
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece to look at the small curved screen of an image intensifier or display. One surface has a
diffraction pattern that corrects the colors, and one is aspheric. The pupil of 15 mm is large, so
the eye may move while walking or driving. The screen is a hollow bowl with the radius 50 mm.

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
- Image: surface 9, sphere with the radius -50.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 6.177 | 1.81356/46.6 |  |
| 2 | 52.362 | 3 | air |  |
| 3 | 43.75 | 3.415 | 1.79390/38.8 | asphere |
| 4 | 79.765 | 1.5 | air | diffractive |
| 5 | 75.764 | 3 | 1.77273/26.4 |  |
| 6 | 18.415 | 1.913 | air |  |
| 7 | 30.555 | 9.99 | 1.77846/47.8 |  |
| 8 | -38.609 | 11.681 | air |  |
| 9 | -50 |  |  | screen of the image tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.1348974E-05 | 6.5900761E-09 | -1.425512E-10 | 4.7071487E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -1.0559225E-03 | 3.3985377E-07 | -6.1732243E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.99 | mm | 0.108 | printed | table 5 |

## Printed but not compared

- Focal lengths of the two groups and of the negative lenses. See [text.md](../text.md).

## Notes

- Two powers of ten have lost their minus sign in the text: P_4 (10^3) and A_4 (10^5). They are read
  as 10^-3 and 10^-5, as in the other tables.
- The patent gives the phase as P_2 Y² + P_4 Y⁴ + …, "times the wavelength". The printed focal
  length only comes out if the sum is a phase in radians, so C2 = P_2 × 0.0005876 / 2π and so on.
- The printed K of 1 is 1+K, so the base is a sphere.
- Aperture: F-number 1.8 and a pupil of 15 mm are printed for all four.
- The table runs from the eye to the display. The real light runs the other way.
- The table was read by an AI from the text of the patent and traced before it was taken.
