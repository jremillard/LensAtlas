# Infrared lens with a diffractive surface, 2 elements, 15.3 mm, f/1.1

- lens: US11119298B2/example-6
- source: US11119298B2
- example: example 6
- type: infrared lens
- elements: 2
- surfaces: even asphere, diffractive
- materials: silicon, chalcogenide glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.3
- f_number: 1.1
- half_field_deg: 12.05
- wavelength_um: 10
- reading: AI

## Description

A lens for a heat camera, with one spherical element of silicon and one aspheric element of
chalcogenide glass whose front is diffractive. A silicon window protects the sensor. By Kyocera,
from the patent "Infrared imaging lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- The number after the material is its index at 10 um. The patent gives no index at other
  wavelengths.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C12 r¹² in mm at the
  design wavelength of 10 um, first order, so in radians 2π φ / 0.01. At another wavelength λ the
  path is φ λ / 10. A negative C2 focuses. The patent numbers the terms C1 to C6. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 13.91.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.05), (0, 14.94).
- Wavelengths: 10 um. The main one is 10 um.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 18.103 | 2.00 | silicon 3.4179 |  |
| 2 | sphere | 25.727 | 3.21 | air |  |
| 3 | sphere | infinity | 3.55 | air | stop |
| 4 | even asphere | -10.121 | 5.00 | chalcogenide glass 2.4944 | diffractive |
| 5 | even asphere | -10.121 | 9.55 | air |  |
| 6 | sphere | infinity | 0.50 | silicon 3.4179 | cover glass |
| 7 | sphere | infinity | 0.50 | air | cover glass |
| 8 | sphere | infinity |  |  | image |

The material column gives the name and the index at 10 um.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.22476E+01 | -1.67973E-03 | 3.04303E-05 | -5.26921E-07 | 0.00000E+00 |
| 5 | 2.77830E-01 | 2.45491E-05 | 1.29380E-06 | -3.82061E-08 | 4.70490E-10 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -6.91708E-03 | 1.39905E-03 | -1.45089E-04 | 7.40636E-06 | -1.83701E-07 | 1.76263E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.3 | mm | 0.061 | printed | table 26 |
| f1 | focal length of the first lens | surfaces 1 and 2 | 21.31 | mm | 0.085 | printed | table 26 |
| bf | paraxial focus from surface 7 |  | 0.50 | mm | 0.15 | printed | table 16, last distance |

## Printed but not compared

- The printed last distance is the best focus at full aperture. The paraxial focus is up to 0.13 mm
  away from it, so its tolerance is wider than usual.
- Contrast (MTF) and plots of the aberrations: see the PDF.
- Largest image height 4.09 mm, in the corner of the sensor.
- Index at 8 and 12 um: not printed, so the color error can not be compared.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The spots are 0.008 mm RMS on the axis, 0.017 mm at the side of the picture and 0.019 mm
  in the corner, about as large as a pixel of 0.012 or 0.017 mm.
- The sign of the diffractive terms was tested. With the other sign the spot on the axis is 0.20 mm.
- The printed angle of view is the horizontal one. The corner is calculated from it for a sensor of
  4:3.
- The spot on the axis is for most of the pupil. The rays at its very rim go astray: with them it is
  0.024 mm.
