# Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm

- lens: US6324015B1/embodiment-2
- source: US6324015B1
- example: Embodiment 2, Table 2, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 20.25
- wavelength_um: 10.6
- reading: AI

## Description

An f-theta lens by Fuse for a carbon dioxide laser. Two turning mirrors move the beam over a field
of 50 x 50 mm, and the pulses drill holes into circuit boards. The lenses are zinc selenide and
germanium. The table runs from the turning mirror to the work.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 10.6 µm, as printed: 2.403 for zinc selenide, 4.003 for
  germanium.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 42.851 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.305 | 6.8 | 2.403 | zinc selenide |
| 2 | 142.057 | 11.6 | air | asphere |
| 3 | -104.489 | 11.6 | 2.403 | zinc selenide |
| 4 | -199.37 | 29.8 | air | asphere |
| 5 | -6388.903 | 15.2 | 4.003 | germanium |
| 6 | -193.332 | 1 | air | asphere |
| 7 | 2363.909 | 11.8 | 2.403 | zinc selenide, asphere |
| 8 | 320.612 | 95.111 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.779 | -1.787E-07 | -3.659E-11 | 4.576E-15 | -1.651E-18 |
| 4 | 3.174 | 2.284E-07 | -1.121E-11 | -1.191E-14 | 2.557E-19 |
| 6 | -2.056 | 2.004E-08 | 7.04E-13 | -3.55E-17 | 4.456E-20 |
| 7 | 0 | 2.967E-08 | -1.581E-13 | -5.356E-16 | 1.611E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Embodiment 2, Table 2, in text.md |
| bf | paraxial image from the last surface |  | 95.111 | mm | 0.38 | printed | data of Embodiment 2, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the point where the beam turns, between the two mirrors, at the printed distance in
  front of the first lens. The scan angle is the field angle.
- The patent prints an average wavefront error of 0.005 wavelengths in the middle of the field and
  0.05 in its corner.
- The aspheric terms of embodiments 3, 4 and 5 and of comparison examples A, B, C and F (Tables 5,
  7, 9, 15, 17, 19 and 24) are missing in the text, so those lenses are not here.
- The half field is 14.325 degrees along the sides and 20.25 degrees in the corner.
- Check of the scan: at 6.75, 13.5 and 20.25 degrees the beam lands at 11.8, 23.6 and 35.3 mm; the
  focal length times the angle gives 11.8, 23.6 and 35.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
