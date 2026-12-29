# Eyepiece, 8 elements, 10 mm

- lens: US4286844A/table-2
- source: US4286844A
- example: table 2 of the patent
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.4861327, 0.5875618, 0.6562725
- reading: AI

## Description

A wide-angle eyepiece by Albert Nagler with an apparent field of 90 degrees and a negative field
lens group, from the patent "Ultrawide angle flat field eyepiece".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.

## System

- Object at infinity.
- Stop: surface 1, the eye pupil. The patent gives the eye relief as "approximately 1.4F", so 14 is
  used.
- Entrance pupil diameter: not given. Use 2. No expected value depends on it.
- Fields, field angle in deg, in y: 0, 35, 45.
- Wavelengths: 0.4861327, 0.5875618, 0.6562725 um. The main one is 0.5875618 um.
- Image: surface 15, plane. Its distance is not printed. It is near the paraxial focus (-15.236).

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14 | air | stop |
| 2 | -45.7 | 7.6 | 1.6204 / 60.3 |  |
| 3 | -12.1 | 0.9 | 1.7174 / 29.5 |  |
| 4 | -23.7 | 0.4 | air |  |
| 5 | 64.6 | 10.1 | 1.6204 / 60.3 |  |
| 6 | -24.9 | 0.9 | 1.7174 / 29.5 |  |
| 7 | -43.4 | 0.4 | air |  |
| 8 | 26.1 | 0.9 | 1.7174 / 29.5 |  |
| 9 | 19 | 10.9 | 1.6204 / 60.3 |  |
| 10 | 82.3 | 10.8 | air |  |
| 11 | infinity | 26.9 | air | field stop |
| 12 | -20.8 | 0.9 | 1.6204 / 60.3 |  |
| 13 | 16.4 | 3 | 1.6727 / 32.2 |  |
| 14 | 65.2 | -15.2 | air | to the image, not printed |
| 15 | infinity |  |  | image |

Materials with two numbers are index / Abbe number at the d line (587.6 nm).

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.51 | printed | table title |
| petzval_radius | Petzval radius, magnitude |  | 150.6 | mm | 2 | printed | text |
| astig_35 | astigmatic difference, magnitude | 35 deg | 0.17 | mm | 0.02 | printed | text |
| astig_45 | astigmatic difference, magnitude | 45 deg | 0.19 | mm | 0.02 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The lenses are traced from the eye. The patent gives its distance only as about 1.4 times the
  focal length, and the astigmatism at 45 degrees changes very fast with it.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and corrected: F-number, which the patent does not give.
- Aperture: the text only says that the picture is sharp up to F/4.
