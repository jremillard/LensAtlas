# Eyepiece for an electronic viewfinder, 5 elements, 17.23 mm

- lens: US10151964B2/example-3
- source: US10151964B2
- example: Example 3, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.23
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Fujifilm from the patent "Ocular lens and imaging
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 17.23 mm, with a half
field of 20.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Half field: 20.2 degrees.
- Image plane: the display, at the printed distance (the last thickness).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 23 | air | stop |
| 2 | infinity | 1.2 | 1.5168 / 64.20 | plane plate |
| 3 | infinity | 1.9061 | air |  |
| 4 | 13.8163 | 3.5992 | 1.9176 / 36.24 | asphere |
| 5 | 16.4341 | 0.3 | air | asphere |
| 6 | 18.1231 | 5.8783 | 1.84999 / 43.00 |  |
| 7 | -82.6819 | 0.1499 | air |  |
| 8 | -85.3993 | 0.8 | 1.98734 / 15.63 |  |
| 9 | 43.4569 | 0.4573 | air |  |
| 10 | 57.5588 | 1.5099 | 1.73223 / 28.39 |  |
| 11 | 10.8053 | 1.0197 | air |  |
| 12 | 9.199 | 4.2013 | 1.84999 / 43.00 | asphere |
| 13 | 58.7897 | 2.0373 | air | asphere |
| 14 | infinity | 0.5 | 1.49023 / 57.49 | plane plate |
| 15 | infinity | 4.3 | air |  |
| 16 | infinity | 0.7 | 1.5168 / 64.20 | plane plate |
| 17 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1 | -6.0207623E-05 | -1.2534842E-05 | -1.4217171E-06 | 3.7992838E-11 | 6.5126319E-09 | 7.3882081E-10 | 4.4725302E-11 | 2.3147311E-12 | 5.8082747E-14 | -3.6835545E-15 | -7.3779337E-16 | -8.0989168E-17 | -5.4966147E-18 | -2.2220389E-19 | 1.2145415E-21 | 1.2681736E-21 | 2.1320381E-23 | 1.2514309E-23 |
| 5 | -1 | -3.8733578E-04 | -6.1685915E-05 | -9.0266762E-07 | 5.8200465E-08 | 7.1220029E-09 | 5.8032573E-10 | 5.4026655E-11 | 3.4412036E-12 | 2.1277977E-13 | 8.9554411E-15 | -1.7158129E-16 | -1.0722735E-16 | -1.3499906E-17 | -1.4688405E-18 | -1.1042048E-19 | -5.4420668E-21 | 1.9778004E-22 | 1.2999362E-22 |
| 12 | -1 | -1.7661126E-03 | 3.9268835E-05 | 1.0793023E-05 | -1.2882935E-07 | -1.0530298E-07 | -9.2385991E-09 | -8.7817014E-11 | 7.1033556E-11 | 4.72608E-12 | -1.8672731E-13 | -1.8818463E-13 | -3.874668E-14 | -5.5920667E-15 | -6.2414456E-16 | -5.4706846E-17 | 3.1103611E-19 | 1.100412E-18 | 2.8857071E-19 |
| 13 | -1 | -1.6921421E-03 | 1.0151114E-04 | 1.6533572E-05 | 9.1333472E-07 | -1.3379196E-08 | -1.193293E-08 | -2.0580012E-09 | -2.4441549E-10 | -2.4604269E-11 | -1.8254643E-12 | -6.8516154E-14 | 7.6801759E-15 | 2.475931E-15 | 4.341784E-16 | 5.1657443E-17 | 4.5763756E-18 | 4.3501876E-19 | 2.9201065E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.23 | mm | 0.0689 | printed | lens table in text.md |
| image | distance of the display from the last surface | light from the object distance given above | 0 | mm | 0.045 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the display to the eye. Here the lens is turned round and the
  light goes from the eye to the display, as is usual for calculating eyepieces, so the display is
  the picture. Radii and aspheric terms have the other sign. Surface n here is surface 18 - n of the
  patent counted from the display.
- Set for an eye that looks at a picture 1 m away (-1 dioptre), so the light from the eye runs
  together toward a point in front of the eye at that distance: a negative object distance is a
  point on the side of the lens.
- The stop is the pupil of the eye.
- The distance from the last plate to the eye point is 23.0000 mm, as in the lens table. The patent
  also prints an eye relief of 25.7 mm: it measures from the last lens, with the plate counted as
  air.
- The patent prints a coefficient KA. The text gives the formula only as a picture. With KA = 1 + K
  (K is the usual conic constant) the lens forms a sharp picture on the display over the whole
  field, with KA = K it does not.
- The table was read by an AI from the text of the patent and traced before it was taken.
