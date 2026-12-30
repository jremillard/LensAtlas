# Albada viewfinder with a bright frame

- lens: US5453809A/embodiment-1
- source: US5453809A
- example: Table 1, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: AI

## Description

A straight viewfinder for a compact camera by Fuji Photo Optical. A bright frame shows the edges
of the picture: it is a metal pattern on the front of the eye lens, and a half mirror on the
curved back of the second lens reflects it to the eye. All parts are of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, the pupil of the eye.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at the eye for
  drawings.
- Half field: 26.2 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -252.8445 | 2.4 | 1.49023 / 57.4 | element 1 |
| 2 | 27.051 | 3.6 | air |  |
| 3 | 127.524 | 2.2 | 1.49023 / 57.4 | element 2 |
| 4 | 48.4496 | 15.26 | air | half mirror that shows the frame |
| 5 | infinity | 3.2 | 1.49023 / 57.4 | carries the picture frame, element 3 |
| 6 | -31.607 | 18 | air |  |
| 7 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4362001 | 0 | -1.724600E-07 | 1.104500E-09 | -2.351200E-12 |
| 4 | -0.99965353 | -5.599800E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.64 |  | 0.03 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light of the subject goes straight through. The way of the light of the frame (from surface
  5 back to surface 4 and again to the eye) is not in the table here.
- The angular magnification of 0.617 holds very close to the axis. The patent prints 0.64. Surface
  1 has a huge negative conic constant, printed as -4.3620 x 10^6, and is almost flat a little
  beside the axis. With a flat surface 1 the magnification is 0.646, which agrees.
- The half field is calculated from the numbers of the text: picture 36 mm long, camera lens of 34
  mm, field factor 0.93. The text gives 35 degrees for the full field as the eye sees it.
- The patent writes the conic term as 1 - k c² h². K here is k - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
