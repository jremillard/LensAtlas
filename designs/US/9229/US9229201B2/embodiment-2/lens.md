# Infrared lens, 4 elements, 2.27 mm, f/1

- lens: US9229201B2/embodiment-2
- source: US9229201B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.27
- f_number: 1
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens by Ningbo Sunny from the patent "Near infrared lens". It has 4 elements with 6
aspheric surfaces. The focal length is 2.27 mm at f/1.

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
- Field: image heights up to 2.27.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5032 | 1.1252 | 1.5222 / 56.0 | asphere |
| 2 | 2.3964 | 4.7657 | air | asphere |
| 3 | -4.3405 | 3.435 | 1.5222 / 56.0 | asphere |
| 4 | -4.0844 | 0.0687 | air | asphere |
| 5 | infinity | 0.0638 | air |  |
| 6 | infinity | 0.7 | 1.5098 / 64.2 | plane plate |
| 7 | infinity | 0.0993 | air | stop |
| 8 | 5.3498 | 2.7057 | 1.7915 / 46.6 |  |
| 9 | -108.9019 | 2.3504 | air |  |
| 10 | -37.169 | 1.3898 | 1.5695 / 29.9 | asphere |
| 11 | -4.3382 | 0.075 | air | asphere |
| 12 | infinity | 0.75 | 1.5098 / 64.2 | plane plate |
| 13 | infinity | 1.4021 | air |  |

Materials are index / Abbe number: the estimated index at 0.85 µm (see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0828 | 5.5384E-03 | -5.1121E-04 | 1.8756E-05 | -3.3284E-07 | 1.8796E-09 | -2.2949E-11 | 1.2341E-12 |
| 2 | -0.6341 | 1.0293E-02 | 7.4501E-04 | -3.1815E-04 | 2.8033E-05 | -1.0201E-06 | -3.0668E-09 | -1.4562E-09 |
| 3 | -0.3716 | -4.0494E-03 | -2.0569E-04 | -4.0892E-05 | 3.3903E-07 | -1.4268E-07 | -3.0926E-09 | 3.2054E-09 |
| 4 | -0.4228 | -4.0971E-04 | -3.1534E-05 | -2.7005E-06 | 4.6058E-07 | -1.5426E-08 | -3.8711E-10 | 1.548E-11 |
| 10 | 166.7381 | -1.0552E-02 | -1.0399E-04 | -1.6711E-04 | 2.3516E-05 | 1.0864E-07 | 1.4125E-08 | -6.4622E-09 |
| 11 | -5.7898 | -3.7581E-03 | -6.7061E-04 | 8.2684E-05 | -3.0586E-06 | 4.4467E-07 | -1.9207E-08 | 2.0274E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this a near infrared lens and names no wavelength. The table prints indices at
  the d line, and with them the focal length comes out about 2 % too short. The lens is written with
  the usual indices of these materials at 0.85 µm: 1.5222 in place of 1.531, 1.5098 in place of
  1.517, 1.7915 in place of 1.804, 1.5695 in place of 1.585. With these the printed focal length is
  met. The printed focal lengths of the four single lenses and the image distance are met too.
- The table was read by an AI from the text of the patent and traced before it was taken.
