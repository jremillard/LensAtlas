# Infrared lens, 4 elements, 3.03 mm, f/1

- lens: US9229201B2/embodiment-1
- source: US9229201B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.03
- f_number: 1
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens by Ningbo Sunny from the patent "Near infrared lens". It has 4 elements with 6
aspheric surfaces. The focal length is 3.03 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is the usual one of this glass or plastic at 0.85 µm, estimated from the printed
  index at the d line and the Abbe number. The Abbe number is the printed one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1500 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.08.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3542 | 1.5 | 1.5222 / 56.0 | asphere |
| 2 | 3.1964 | 6.3628 | air | asphere |
| 3 | -5.7885 | 4.575 | 1.5222 / 56.0 | asphere |
| 4 | -5.449 | 0.0919 | air | asphere |
| 5 | infinity | 0.0832 | air |  |
| 6 | infinity | 0.7 | 1.5098 / 64.2 | plane plate |
| 7 | infinity | 0.1264 | air | stop |
| 8 | 7.1267 | 3.6 | 1.7915 / 46.6 |  |
| 9 | -145.1524 | 3.1342 | air |  |
| 10 | -49.795 | 1.85 | 1.5695 / 29.9 | asphere |
| 11 | -5.7482 | 0.9399 | air | asphere |
| 12 | infinity | 0.75 | 1.5098 / 64.2 | plane plate |
| 13 | infinity | 1.19 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0811 | 2.3362E-03 | -1.2134E-04 | 2.503E-06 | -2.4976E-08 | 7.9173E-11 | -5.4554E-13 | 1.6517E-14 |
| 2 | -0.6338 | 4.3314E-03 | 1.7707E-04 | -4.2477E-05 | 2.1039E-06 | -4.3143E-08 | -7.1926E-11 | -1.9559E-11 |
| 3 | -0.3649 | -1.7167E-03 | -4.8984E-05 | -5.4706E-06 | 2.5763E-08 | -6.0404E-09 | -6.6963E-11 | 4.28E-11 |
| 4 | -0.4237 | -1.7078E-04 | -7.2242E-06 | -3.5677E-07 | 3.4687E-08 | -6.5824E-10 | -8.8487E-12 | 2.066E-13 |
| 10 | 164.1206 | -4.4378E-03 | -2.3426E-05 | -2.2179E-05 | 1.7702E-06 | 4.3139E-09 | 3.021E-10 | -8.5061E-11 |
| 11 | -5.7634 | -1.5712E-03 | -1.5702E-04 | 1.1127E-05 | -2.2575E-07 | 1.8733E-08 | -4.5588E-10 | 3.6891E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.01212 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this a near infrared lens and names no wavelength. The table prints indices at
  the d line, and with them the focal length comes out about 2 % too short. The lens is written with
  the usual indices of these materials at 0.85 µm: 1.5222 in place of 1.531, 1.5098 in place of
  1.517, 1.7915 in place of 1.804, 1.5695 in place of 1.585. With these the printed focal length is
  met. The printed focal lengths of the four single lenses and the image distance are met too.
- The table was read by an AI from the text of the patent and traced before it was taken.
