# Eyepiece for an electronic viewfinder, 5 elements, 16.3 mm

- lens: US11231531B2/example-1
- source: US11231531B2
- example: Example 1, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.3
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Finder optical system and imaging device"
by FUJIFILM Corporation. It has 5 lens elements. A diffractive surface between two resin layers
corrects the color. The lenses with strong aspheres make the field wide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.58756 um, first order. At another wavelength λ the path is φ λ /
  0.58756 (λ in um). A negative C2 focuses.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 19.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 6.4.
- No image: the light leaves at -1 diopters, as if from a point (minus) or toward a point (plus) at
  1 m in front of the eye. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.51680/64.20 | cover of the display, plane-parallel plate |
| 2 | infinity | 4.3 | air |  |
| 3 | infinity | 1 | 1.49023/57.49 | base plate |
| 4 | infinity | 0.004 | 1.70854/34.70 | resin layer |
| 5 | infinity | 0 | air | diffractive |
| 6 | infinity | 0.004 | 1.69895/30.13 | resin layer |
| 7 | infinity | 1 | 1.49023/57.49 | base plate |
| 8 | infinity | 2.207 | air |  |
| 9 | -400.047 | 5.3452 | 1.85135/40.10 | asphere |
| 10 | -11.1394 | 3.3279 | air | asphere |
| 11 | -13.4479 | 0.8462 | 1.89286/20.36 |  |
| 12 | -52.1231 | 0.6 | air |  |
| 13 | -65.3257 | 6.7665 | 1.90525/35.04 |  |
| 14 | -17.3839 | 0.1 | air |  |
| 15 | -26.8882 | 3.6066 | 1.85135/40.10 | asphere |
| 16 | -26.4963 | 1.7133 | air | asphere |
| 17 | infinity | 1.2 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 18 | infinity | 22.5 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 4.000009 | -3.5961857E-05 | 8.9602487E-05 | -7.8647934E-06 | -1.5353333E-07 | 1.6401391E-08 | 1.5386251E-09 | 1.5494943E-10 | -1.1706456E-11 | -9.8950361E-13 | -2.7250842E-15 | -1.3417179E-14 | 2.4059085E-16 | -2.0809756E-17 | 9.8743917E-18 | 9.67944E-19 | 6.8926581E-20 | -1.306541E-20 |
| 10 | -2.8475383 | 1.3354426E-04 | -2.0550492E-05 | 4.3810021E-06 | 3.6630795E-08 | -1.4938581E-08 | -8.8271292E-10 | -1.2472762E-11 | -5.0226524E-12 | -1.2244807E-12 | 2.8246172E-14 | -2.0520988E-15 | 9.2357895E-16 | 1.647046E-16 | -5.8177161E-18 | -8.5517959E-20 | -1.1936294E-20 | -2.7560664E-21 |
| 15 | -5.6149513 | 3.798424E-04 | -1.1562597E-05 | -7.7747174E-07 | -3.0036185E-08 | -5.6654011E-10 | 5.8435694E-11 | 6.4115697E-12 | 6.6808385E-13 | 4.348525E-14 | 3.7572073E-16 | 1.4454509E-16 | 8.8398458E-18 | -1.126223E-19 | -1.053537E-19 | -2.0951124E-21 | -6.357423E-22 | -4.5728821E-23 |
| 16 | -4.5623086 | 1.8093663E-04 | 1.1051676E-05 | -6.7559777E-07 | -1.1671632E-07 | -2.9631033E-09 | 5.8586771E-12 | 8.4620298E-12 | 2.2443531E-12 | 3.543779E-13 | 5.0268352E-15 | 1.7014196E-15 | -3.9017131E-17 | -1.5952579E-17 | -2.4804551E-18 | 6.9298316E-20 | 3.5533802E-21 | 2.6425217E-22 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -0.005247398 | 2.564363e-05 | -6.53152e-07 | 6.683801e-09 | -1.693642e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.3 | mm | 0.0652 | printed | data of Example 1 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.1 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1. Its size is not printed. The real ray that passes the
  center of the pupil at 21 degrees, half of the diagonal field of view, comes from the height 6.4
  mm; that is used for the field.
- Elements: the lenses, and the plate with the diffractive surface counted as one. The two cover
  plates are not counted.
- Diffractive surface: the patent prints the phase coefficients P in radians. They are multiplied by
  the wavelength / (2 pi) here. The focal length of the diffractive surface that follows from P2
  agrees with the printed condition value (3).
- Aspheres: the patent uses KA = 1 + K.
- The table holds for -1 diopter. The lenses move together to change it.
- The table was read by an AI from the text of the patent and traced before it was taken.
