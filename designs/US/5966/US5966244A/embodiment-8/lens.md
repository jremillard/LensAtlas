# Viewfinder eyepiece with a flat diffractive plate, embodiment 8, 71.4 mm

- lens: US5966244A/embodiment-8
- source: US5966244A
- example: Embodiment 8, table 8 in text.md
- type: viewfinder eyepiece
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 71.4
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece for the viewfinder of a camera by Minolta, from the patent "Viewfinder optical system".
A flat glass plate with a pattern of fine rings stands behind a single plastic lens and takes away
its color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 in mm at the design wavelength of
  546.07 nm, first order. At another wavelength λ the path is φ λ / 546.07. A negative C2 focuses.
  The patent prints the phase as (2π/λ) C1 h²; C1 is the C2 of the table here.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.25 | air | stop |
| 2 | infinity | 1.35 | 1.5168 / 64.12 | plate, element 1 |
| 3 | infinity | 4 | air | diffractive |
| 4 | -26.76919 | 8.3 | 1.49329 / 57.82 | element 2, asphere |
| 5 | -17.18162 | 73.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | -3.08E-05 |

| surface | C2 |
|---|---|
| 3 | -4.970000E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.4 | printed | Embodiment 8, table 8 in text.md |
| bf | paraxial focus from the last surface |  | 73.1 | mm | 0.4 | printed | Embodiment 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the indices of all examples are those of the e line (546.1 nm). The head said
  the d line before.
- The table runs backwards, from the pupil of the eye to the ground glass.
- The focal length is not printed. It follows from the printed ratio of the powers, 0.071, and the
  coefficient of the diffractive face: 0.071 / (2 x 4.97 x 10^-4) = 71.4 mm. The table gives 71.40
  mm.
- The ground glass stands where the eye sees it 1 m away (-1 dioptre).
- The table was read by an AI from the text of the patent and traced before it was taken.
