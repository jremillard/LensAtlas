# Concentric lens with two half mirrors, 45 mm, f/4.5

- lens: US5644436A/example-7
- source: US5644436A
- example: Example 7 in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- f_number: 4.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A thick lens by Olympus for displays worn on the head, or for a camera. Its two curved outer faces
are half mirrors, bent around the pupil of the eye. The light goes through the first, back from the
second, back again from the first, and out through the second. Two glasses with different dispersion
correct the colors. The focal length is 45 mm, with a pupil of 10 mm and a field of 90 degrees. A
flat front plate with polarizer and a separate lens stand before it, to keep out light that is not
reflected.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Half field: 45 degrees.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.239 | air | stop, pupil |
| 2 | sphere | infinity | 4 | 1.5163 / 64.1 |  |
| 3 | sphere | infinity | 12 | 1.755 / 27.6 |  |
| 4 | sphere | -164.4962 | 5 | air |  |
| 5 | sphere | -94.566 | 2 | 1.6274 / 35.6 |  |
| 6 | sphere | infinity | 2 | 1.5163 / 64.1 |  |
| 7 | sphere | infinity | 17.969 | 1.5517 / 64.5 |  |
| 8 | sphere | -79.3677 | -17.969 | mirror | second half mirror |
| 9 | sphere | infinity | -2 | 1.5163 / 64.1 |  |
| 10 | sphere | infinity | -2 | 1.6274 / 35.6 |  |
| 11 | sphere | -94.566 | 2 | mirror | first half mirror |
| 12 | sphere | infinity | 2 | 1.5163 / 64.1 |  |
| 13 | sphere | infinity | 17.969 | 1.5517 / 64.5 |  |
| 14 | sphere | -79.3677 | 8.085 | air | to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.01 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 8.085 | mm | 0.005 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the pupil of the eye to the display, as the patent prints it. The same
  surfaces are passed three times: each pass has its own row.
- Rows 8 and 11 are the reflections at the half mirrors. They transmit 20 to 80 % of the light.
- The patent prints F-number 4.5; focal length over pupil diameter gives 4.50.
- The text names two polarizers, P1 and P2; plates of 1.5163 glass stand for them in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
