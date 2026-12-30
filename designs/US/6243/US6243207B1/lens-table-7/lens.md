# Eyepiece, 5 elements, 46.112 mm

- lens: US6243207B1/lens-table-7
- source: US6243207B1
- example: Equations (17) in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.112
- half_field_deg: 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display that the user looks into without wearing it. It shows a virtual image and
has a large distance to the eye, so that the image stays sharp when the eye moves by 9 mm. The light
is followed from the eye to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 35 in front of surface 1.
- Entrance pupil diameter: 4.
- Half field: 20.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.95438 | 15.243933 | 1.624863 / 59.3331 | element 1 |
| 2 | -81.59796 | 3 | 1.755 / 27.6 | element 2 |
| 3 | 262.8885 | 0.1 | air |  |
| 4 | 35.32537 | 5.265233 | 1.634506 / 57.5452 | element 3 |
| 5 | 42.57455 | 18.82572 | air |  |
| 6 | 29.86996 | 13.203455 | 1.543031 / 65.1511 | element 4 |
| 7 | -118.63999 | 2.892257 | air |  |
| 8 | -251.38234 | 11.893973 | 1.755 / 27.6 | element 5, asphere |
| 9 | 40.33824 | 4.601645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | -3.44216E-05 | 3.73255E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.112 | mm | 0.184 | printed | Equations (17) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed for 525 nm. The indices are those of the d line, which makes the
  traced focal length 0.1 percent longer.
- The patent does not print the distance to the screen on which the image lies.
- The table was read by an AI from the text of the patent and traced before it was taken.
