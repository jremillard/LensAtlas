# Eyepiece for an electronic viewfinder, 5 elements, 16.3 mm

- lens: US11231531B2/example-3
- source: US11231531B2
- example: Example 3, in text.md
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
- Field: object heights up to 6.41.
- No image: the light leaves at -1 diopters, as if from a point (minus) or toward a point (plus) at
  1 m in front of the eye. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.51680/64.20 | cover of the display, plane-parallel plate |
| 2 | infinity | 4.3 | air |  |
| 3 | infinity | 1 | 1.49023/57.49 | base plate |
| 4 | infinity | 0.004 | 1.70842/34.63 | resin layer |
| 5 | infinity | 0 | air | diffractive |
| 6 | infinity | 0.004 | 1.69895/30.13 | resin layer |
| 7 | infinity | 1 | 1.49023/57.49 | base plate |
| 8 | 5000 | 2.207 | air |  |
| 9 | -454.1618 | 5.3676 | 1.85135/40.10 | asphere |
| 10 | -11.2017 | 3.2101 | air | asphere |
| 11 | -13.3876 | 0.8475 | 1.89286/20.36 |  |
| 12 | -50.9592 | 0.6 | air |  |
| 13 | -66.4733 | 6.7665 | 1.90525/35.04 |  |
| 14 | -17.4774 | 0.1 | air |  |
| 15 | -26.8883 | 3.6877 | 1.85135/40.10 | asphere |
| 16 | -26.4618 | 1.7228 | air | asphere |
| 17 | infinity | 1.2 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 18 | infinity | 22.5 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 4.0000031 | -3.7548077E-05 | 8.972505E-05 | -7.8550043E-06 | -1.5296834E-07 | 1.6425401E-08 | 1.5366756E-09 | 1.5409508E-10 | -1.1881923E-11 | -9.9283713E-13 | -2.6916271E-15 | -1.3404867E-14 | 2.4382751E-16 | -2.0312016E-17 | 9.9333059E-18 | 9.6724075E-19 | 6.9320698E-20 | -1.3100837E-20 |
| 10 | -2.8274321 | 1.4072469E-04 | -2.036973E-05 | 4.3639634E-06 | 3.5142199E-08 | -1.5089037E-08 | -9.2868965E-10 | -1.417012E-11 | -4.7601886E-12 | -1.234871E-12 | 3.0200748E-14 | -1.7919322E-15 | 9.2009809E-16 | 1.6388687E-16 | -5.89388E-18 | -7.7523E-20 | -1.2594508E-20 | -2.7061754E-21 |
| 15 | -5.9999906 | 3.7443889E-04 | -1.1244252E-05 | -7.7088166E-07 | -3.0432222E-08 | -5.6015957E-10 | 5.9006859E-11 | 6.4825717E-12 | 7.0375498E-13 | 4.3182853E-14 | 4.7716049E-16 | 1.4219753E-16 | 1.03777E-17 | -2.2890948E-20 | -2.2835678E-19 | -4.5300997E-23 | -3.7418479E-22 | -2.8924966E-23 |
| 16 | -5.963109 | 1.6910732E-04 | 1.0911263E-05 | -6.4564359E-07 | -1.1322419E-07 | -2.8643821E-09 | 1.60457E-11 | 1.0261878E-11 | 1.7911362E-12 | 3.5855961E-13 | 5.3425147E-15 | 1.5411996E-15 | -3.6870276E-17 | -1.5532294E-17 | -2.4739641E-18 | 8.0087424E-20 | 2.8509521E-21 | 2.7326097E-22 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -0.005490241 | 2.722908e-05 | -5.740666e-07 | 5.314467e-09 | -1.158419e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.3 | mm | 0.0652 | printed | data of Example 3 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.1 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1. Its size is not printed. The real ray that passes the
  center of the pupil at 21 degrees, half of the diagonal field of view, comes from the height 6.41
  mm; that is used for the field.
- Elements: the lenses, and the plate with the diffractive surface counted as one. The two cover
  plates are not counted.
- Diffractive surface: the patent prints the phase coefficients P in radians. They are multiplied by
  the wavelength / (2 pi) here. The focal length of the diffractive surface that follows from P2
  agrees with the printed condition value (3).
- Aspheres: the patent uses KA = 1 + K.
- The table holds for -1 diopter. The lenses move together to change it.
- The table was read by an AI from the text of the patent and traced before it was taken.
