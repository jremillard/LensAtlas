# Projector of the framing mark in a viewfinder, 26.8 mm

- lens: US5745302A/table-4
- source: US5745302A
- example: Table IV in text.md
- type: viewfinder eyepiece
- elements: 1
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.761
- wavelength_um: 0.5876
- reading: AI

## Description

The part of a viewfinder that shows the bright frame, by Fuji, from the patent "Inverted Galilean
type zoom finder lens system". The eyepiece lens has a rim that works as a second system. The light
of the marks enters through the flat rim, is reflected by the mirrored rim of the other side, then
by the half-transparent front face, and leaves through the eyepiece face to the eye. One piece of
plastic does all of this. The table runs backwards, from the eye to the marks.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, the pupil of the eye.
- Aperture: not given. The middle of the light is blocked. No expected value depends on it. Use a
  pupil of 2 mm at the eye for drawings.
- Field: not given.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14.5 | air | pupil of the eye |
| 2 | even asphere | 5.226 | 6.5 | 1.49023 / 57.6 | face next to the eye |
| 3 | sphere | 4.185 | -6.5 | mirror | half-transparent front face |
| 4 | even asphere | 16.5 | 7.9 | mirror | mirrored rim |
| 5 | sphere | infinity | 48.678 | air | flat rim |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2553 | -3.2515E-04 | 4.1631E-07 | -1.1921E-07 | -4.5462E-09 |
| 4 | 0.0508 | -1.9887E-05 | 3.5151E-09 | -6.3754E-10 | 1.1992E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.761 | mm | 0.05 | printed | text below table IV |
| bf | paraxial focus from the last surface |  | 48.678 | mm | 0.1 | printed | text below table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of the eye face as -5.226 and that of the mirrored rim as 16.500. The
  printed curvatures are +0.191351 and +0.060606. With all curvatures positive the focal length and
  the back focal length fit to the last digit.
- The conic constants are one less than printed, as in the other tables of the patent.
- The focal length is that of the paraxial formula; the light uses only the outer ring of the faces.
- The table was read by an AI from the text of the patent and traced before it was taken.
