# Eyepiece for a small display with a diffractive surface, 2 elements, f/2.2

- lens: US6785054B1/example-3
- source: US6785054B1
- example: embodiment 3, table 3
- type: eyepiece
- elements: 2
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.95
- f_number: 2.2
- half_field_deg: 10.5
- wavelength_um: 0.56, 0.51, 0.61
- reading: AI

## Description

A magnifier that shows a tiny display to the eye, with two plastic lenses. A diffractive pattern on
the back of the first lens corrects the color error. The display lies behind a thin plate, the
polarizing beam splitter, an air gap and a cover plate. By Eastman Kodak, from the patent "Optical
magnifier suitable for use with a microdisplay device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the eye to the display, against the light. Thickness is the distance to the
  next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere. The patent calls the terms D, E, F, G and H.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.56 um, first order, so in radians 2π φ / 0.00056. At another wavelength λ
  the path is φ λ / 0.56. A negative C2 focuses. The patent numbers the terms C1 to C4. Here the
  number is the power of r.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5), (0, 7.4), (0, 10.5).
- Wavelengths: 0.56, 0.51, 0.61 um. The main one is 0.56 um.
- Image: surface 9, sphere with the radius -30.5417.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.000 | air | stop, the pupil of the eye |
| 2 | even asphere | 6.0751 | 4.091 | 1.492 / 57.8 | surface 1 in the patent |
| 3 | sphere | 19.2401 | 1.264 | air | surface 2 in the patent, diffractive |
| 4 | sphere | -39.0234 | 2.750 | 1.590 / 30.8 | surface 3 in the patent |
| 5 | even asphere | -16.5587 | 2.441 | air | surface 4 in the patent |
| 6 | sphere | infinity | 0.330 | 1.550 / 55.0 | surface 5 in the patent |
| 7 | sphere | infinity | 4.635 | air | surface 6 in the patent |
| 8 | sphere | infinity | 0.725 | 1.570 / 55.0 | surface 7 in the patent |
| 9 | sphere | -30.5417 |  |  | image, the display |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.20370475E-03 | 0.86070374E-05 | -0.70916812E-06 | 0.24289232E-07 | -0.31512663E-09 |
| 5 | 0 | 0.95297402E-03 | -0.15864043E-04 | 0.62224391E-05 | -0.47132486E-06 | 0.17717982E-07 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -3.32269E-03 | 4.52118E-05 | -1.71275E-06 | 5.78513E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | image height | field (0, 10.5) | 2.4 | mm | 0.05 | printed | text, object semi-diagonal and field of view |
| bf | paraxial focus from surface 8, inside the plate |  | 0.725 | mm | 0.1 | printed | table 3, last thickness |

## Printed but not compared

- Contrast (MTF) at 21 line pairs per mm: see the PDF.
- The text gives focal lengths from 12.87 to 13.05 mm for the seven embodiments together, but not
  which one has which.
- Total length of the lens: see the table in the patent.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The focal length comes out as 12.95 mm. The spots for a pupil of 3 mm are 0.0006 mm RMS on
  the axis and 0.004 mm at the edge.
- The sign of the diffractive terms was tested: with it, the picture has the same size to 0.8 um at
  0.51 and 0.61 um. At 0.56 um it differs from them by up to 2.7 um.
- The equations of the asphere and of the phase are pictures in the text. On the page they can be
  read, and they are the ones given here.
- The patent also prints a clear aperture of 10.20 mm for its surface 1, and that 25 to 35 % of the
  light is lost in the corner. Without that aperture some rays of the corner miss the lens.
