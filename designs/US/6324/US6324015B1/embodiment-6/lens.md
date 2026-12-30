# Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm

- lens: US6324015B1/embodiment-6
- source: US6324015B1
- example: Embodiment 6, Table 10, in text.md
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
- Stop: 45.075 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.118 | 15.7 | 2.403 | zinc selenide, asphere |
| 2 | infinity | 14.6 | air |  |
| 3 | -58.739 | 4.1 | 2.403 | zinc selenide, asphere |
| 4 | 194.437 | 11.1 | air |  |
| 5 | infinity | 13.6 | 2.403 | zinc selenide |
| 6 | -91.244 | 2.1 | air | asphere |
| 7 | 190.869 | 9.3 | 2.403 | zinc selenide, asphere |
| 8 | infinity | 91.771 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.994 | -4.383E-08 | 2.335E-10 | -3.533E-13 | 1.202E-16 |
| 3 | -5.649 | -4.14E-07 | 9.64E-11 | 3.347E-13 | -1.385E-16 |
| 6 | -0.909 | 1.329E-07 | -9.518E-11 | 3.095E-14 | -4.77E-18 |
| 7 | -0.285 | -2.098E-07 | 1.719E-11 | 4.429E-15 | -1.408E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Embodiment 6, Table 10, in text.md |
| bf | paraxial image from the last surface |  | 91.771 | mm | 0.367 | printed | data of Embodiment 6, Table 10, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the point where the beam turns, between the two mirrors, at the printed distance in
  front of the first lens. The scan angle is the field angle.
- The patent prints an average wavefront error of 0.006 wavelengths in the middle of the field and
  0.06 in its corner.
- The aspheric terms of embodiments 3, 4 and 5 and of comparison examples A, B, C and F (Tables 5,
  7, 9, 15, 17, 19 and 24) are missing in the text, so those lenses are not here.
- The half field is 14.325 degrees along the sides and 20.25 degrees in the corner.
- Check of the scan: at 6.75, 13.5 and 20.25 degrees the beam lands at 11.8, 23.6 and 35.4 mm; the
  focal length times the angle gives 11.8, 23.6 and 35.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
