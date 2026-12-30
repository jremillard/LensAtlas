# Eyepiece for an electronic viewfinder, 5 elements, 16.3 mm

- lens: US11231531B2/example-4
- source: US11231531B2
- example: Example 4, in text.md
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
| 4 | -500 | 0.004 | 1.70822/34.52 | resin layer |
| 5 | -500 | 0 | air | diffractive |
| 6 | -500 | 0.004 | 1.69895/30.13 | resin layer |
| 7 | -500 | 1 | 1.49023/57.49 | base plate |
| 8 | infinity | 2.207 | air |  |
| 9 | -456.0348 | 5.3571 | 1.85135/40.10 | asphere |
| 10 | -11.1921 | 3.1222 | air | asphere |
| 11 | -13.4456 | 0.8485 | 1.89286/20.36 |  |
| 12 | -53.7238 | 0.6816 | air |  |
| 13 | -69.4865 | 6.7665 | 1.90525/35.04 |  |
| 14 | -17.5553 | 0.1 | air |  |
| 15 | -26.8882 | 3.6894 | 1.85135/40.10 | asphere |
| 16 | -26.4582 | 1.7338 | air | asphere |
| 17 | infinity | 1.2 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 18 | infinity | 22.5 | air |  |
| 19 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 4 | -3.6400904E-05 | 8.9703654E-05 | -7.8589686E-06 | -1.5328068E-07 | 1.6402208E-08 | 1.5348043E-09 | 1.5398781E-10 | -1.1770358E-11 | -9.947175E-13 | -2.6920458E-15 | -1.3418342E-14 | 2.4290915E-16 | -2.0377313E-17 | 9.930127E-18 | 9.6752084E-19 | 6.9432858E-20 | -1.3099954E-20 |
| 10 | -2.8796326 | 1.3880141E-04 | -2.0467878E-05 | 4.3693659E-06 | 3.5616651E-08 | -1.5049261E-08 | -9.3469917E-10 | -1.4298133E-11 | -4.7479347E-12 | -1.2369048E-12 | 3.0345702E-14 | -1.7780241E-15 | 9.2214911E-16 | 1.642272E-16 | -5.9220516E-18 | -7.9297237E-20 | -1.2605171E-20 | -2.7021944E-21 |
| 15 | -6.0000085 | 3.7236533E-04 | -1.1183507E-05 | -7.6622944E-07 | -3.0117E-08 | -5.5589395E-10 | 6.0644652E-11 | 6.4209686E-12 | 7.1205807E-13 | 4.2289927E-14 | 3.1635821E-16 | 1.3358838E-16 | 9.744161E-18 | -1.2436995E-19 | -1.9955297E-19 | -2.2302927E-22 | -4.0644484E-22 | -2.9341464E-23 |
| 16 | -5.510684 | 1.7007229E-04 | 1.0913815E-05 | -6.437527E-07 | -1.1361527E-07 | -2.8179574E-09 | 1.8066089E-11 | 1.0122582E-11 | 1.7209812E-12 | 3.6162409E-13 | 5.449957E-15 | 1.5590973E-15 | -3.6906018E-17 | -1.5563167E-17 | -2.4789199E-18 | 7.6755634E-20 | 2.9658254E-21 | 2.8600577E-22 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 5 | -0.005667375 | 3.215886e-05 | -6.091458e-07 | 5.102895e-09 | -8.861542e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.3 | mm | 0.0652 | printed | data of Example 4 in text.md |
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | -1 | 1/m | 0.1 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Surface 15: the table prints KA = 5.0000085E+00. Examples 1 and 3 have -4.61 and -5.0000 there,
  and with the plus sign no ray from the edge of the display reaches the pupil. With -5.0000085 the
  field agrees with that of the other examples (6.41 mm). The minus sign is taken as lost, so K =
  -6.0000085.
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
