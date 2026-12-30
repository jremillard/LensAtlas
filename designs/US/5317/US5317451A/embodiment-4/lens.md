# Albada viewfinder with a half mirror, 4 elements, 0.44 times

- lens: US5317451A/embodiment-4
- source: US5317451A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Albada finder". It has 4
elements and shows the scene 0.44 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3000 from surface 1.
- Stop: 15 behind surface 8, as printed in the patent.
- Aperture: 3 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.918 | 1.5 | 1.49176 / 57.4 | element 1 |
| 2 | 13.029 | 3.77 | air |  |
| 3 | -32.916 | 3 | 1.49176 / 57.4 | element 2 |
| 4 | 75.084 | 13.57 | air |  |
| 5 | infinity | 3 | 1.49176 / 57.4 | element 3 |
| 6 | -26.048 | 6.16 | air |  |
| 7 | 73.057 | 3 | 1.49176 / 57.4 | element 4 |
| 8 | infinity | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.44 |  | 0.006 | printed | Embodiment 4 in text.md |
| fo | focal length of the objective, surfaces 1 to 4 |  | -17.43 | mm | 0.03 | printed | Table 5 in text.md |
| fe | focal length of the eyepiece, surfaces 5 to 8 |  | 40.28 | mm | 0.05 | printed | Table 5 in text.md |
| element_1 | focal length of element 1 |  | -30.59 | mm | 0.122 | printed | Table 5 in text.md |
| element_2 | focal length of element 2 |  | -46.11 | mm | 0.184 | printed | Table 5 in text.md |
| element_3 | focal length of element 3 |  | 52.97 | mm | 0.212 | printed | Table 5 in text.md |
| element_4 | focal length of element 4 |  | 148.6 | mm | 0.594 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the pupil of the eye ("eye ring"), printed with a diameter of 3 mm.
- Calculated for an object at infinity: magnification 0.442; the light reaches the eye with -1.13
  diopters. For an object at 3 m it is -1.20 diopters.
- The patent prints -1.2 diopters for an object at 3 m, a lens length of 34.00 mm and an eye relief
  of 15 mm; all follow.
- Surface 5 carries the bright frame and surface 4 a half mirror that shows it to the eye. This
  second path (the "albada system") is not in the table here.
- The table was read by an AI from the text of the patent and traced before it was taken.
