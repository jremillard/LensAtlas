# Headset eyepiece, 3 elements, about 24 mm

- lens: US12560785B2/embodiments-1-to-3
- source: US12560785B2
- example: Embodiments 1 to 3, in text.md
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.909 to 22.636
- f_number: not given
- half_field_deg: 48.325 to 56.195
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by AAC Raytech from the patent "Optical system". It has 3 elements and five
aspheric surfaces. The third lens moves to adapt the eyepiece to short-sighted eyes. The focal
length is 23.909 mm at 4 dioptres and 22.636 mm at 8 dioptres. The light is reflected twice between
a half mirror and a reflecting polarizer, so the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Aperture: 10 mm diameter at the stop.
- Half field: see the table.
- Image: surface 16, plane.

| position | focal length | object distance | half field (deg) | d5 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | not given | infinity | 48.325 | 5.712 | -5.712 | 5.712 | 0.986 |
| 2 | 23.909 | -250 | 51.875 | 2.912 | -2.912 | 2.912 | 3.639 |
| 3 | 22.636 | -125 | 56.195 | 0.198 | -0.198 | 0.198 | 6.375 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 332.665 | 2.56 | 1.5444 / 56.28 | element 1 |
| 3 | sphere | infinity | 0.802 | air |  |
| 4 | even asphere | 156.996 | 4.603 | 1.5444 / 56.28 | element 2 |
| 5 | even asphere | 325.623 | d5 | air |  |
| 6 | even asphere | 255.194 | 3.871 | 1.5444 / 56.28 | element 3 |
| 7 | even asphere | -98.656 | -3.871 | mirror | half mirror |
| 8 | even asphere | 255.194 | d8 | air |  |
| 9 | even asphere | 325.623 | -4.603 | 1.5444 / 56.28 | element 2, passed again |
| 10 | even asphere | 156.996 | -0.802 | air |  |
| 11 | sphere | infinity | 0.802 | mirror | reflecting polarizer |
| 12 | even asphere | 156.996 | 4.603 | 1.5444 / 56.28 | element 2, passed again |
| 13 | even asphere | 325.623 | d13 | air |  |
| 14 | even asphere | 255.194 | 3.871 | 1.5444 / 56.28 | element 3, passed again |
| 15 | even asphere | -98.656 | d15 | air | to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 20.0363 | -3.63624E-06 | 6.70601E-08 | -4.31754E-10 | 2.01629E-12 | -6.9854E-15 | 1.83706E-17 | -3.444E-20 | 3.22603E-23 | -7.04406E-27 | 3.46748E-29 | -6.30273E-32 | -3.163E-35 | 2.1128E-38 | 6.61831E-41 |
| 4 | 2.22187 | -6.1908E-06 | -1.13863E-08 | 8.98572E-11 | -4.3523E-13 | 1.63725E-15 | -3.81693E-18 | 5.35135E-21 | -4.06856E-24 | 8.74553E-28 | 1.78518E-31 | 4.27116E-34 | -2.06549E-37 | -2.05761E-40 | 6.36226E-43 |
| 5 | -72.433 | -1.34171E-05 | 3.312E-08 | -1.5625E-10 | 4.73742E-13 | -6.64306E-16 | 2.49582E-20 | 1.32939E-21 | -1.69466E-24 | 4.60879E-28 | -6.93601E-32 | 2.24923E-35 | -1.65443E-38 | 1.86199E-40 | 1.04378E-42 |
| 6 | -71.1965 | -3.20162E-06 | 6.4845E-09 | -2.59306E-11 | 5.32606E-14 | -2.03468E-16 | 8.22742E-19 | -1.75606E-21 | 1.70486E-24 | -6.34885E-28 | -6.20176E-32 | -9.3774E-35 | 5.68353E-38 | 2.04409E-40 | 2.26888E-43 |
| 7 | -3.36005 | 7.73953E-07 | -1.02637E-08 | 8.1426E-11 | -4.10214E-13 | 1.26611E-15 | -2.39813E-18 | 2.6961E-21 | -1.65442E-24 | 4.22126E-28 | -2.20328E-32 | 2.29331E-35 | -4.2905E-38 | -7.7267E-42 | 1.22267E-43 |
| 8 | -71.1965 | -3.20162E-06 | 6.4845E-09 | -2.59306E-11 | 5.32606E-14 | -2.03468E-16 | 8.22742E-19 | -1.75606E-21 | 1.70486E-24 | -6.34885E-28 | -6.20176E-32 | -9.3774E-35 | 5.68353E-38 | 2.04409E-40 | 2.26888E-43 |
| 9 | -72.433 | -1.34171E-05 | 3.312E-08 | -1.5625E-10 | 4.73742E-13 | -6.64306E-16 | 2.49582E-20 | 1.32939E-21 | -1.69466E-24 | 4.60879E-28 | -6.93601E-32 | 2.24923E-35 | -1.65443E-38 | 1.86199E-40 | 1.04378E-42 |
| 10 | 2.22187 | -6.1908E-06 | -1.13863E-08 | 8.98572E-11 | -4.3523E-13 | 1.63725E-15 | -3.81693E-18 | 5.35135E-21 | -4.06856E-24 | 8.74553E-28 | 1.78518E-31 | 4.27116E-34 | -2.06549E-37 | -2.05761E-40 | 6.36226E-43 |
| 12 | 2.22187 | -6.1908E-06 | -1.13863E-08 | 8.98572E-11 | -4.3523E-13 | 1.63725E-15 | -3.81693E-18 | 5.35135E-21 | -4.06856E-24 | 8.74553E-28 | 1.78518E-31 | 4.27116E-34 | -2.06549E-37 | -2.05761E-40 | 6.36226E-43 |
| 13 | -72.433 | -1.34171E-05 | 3.312E-08 | -1.5625E-10 | 4.73742E-13 | -6.64306E-16 | 2.49582E-20 | 1.32939E-21 | -1.69466E-24 | 4.60879E-28 | -6.93601E-32 | 2.24923E-35 | -1.65443E-38 | 1.86199E-40 | 1.04378E-42 |
| 14 | -71.1965 | -3.20162E-06 | 6.4845E-09 | -2.59306E-11 | 5.32606E-14 | -2.03468E-16 | 8.22742E-19 | -1.75606E-21 | 1.70486E-24 | -6.34885E-28 | -6.20176E-32 | -9.3774E-35 | 5.68353E-38 | 2.04409E-40 | 2.26888E-43 |
| 15 | -3.36005 | 7.73953E-07 | -1.02637E-08 | 8.1426E-11 | -4.10214E-13 | 1.26611E-15 | -2.39813E-18 | 2.6961E-21 | -1.65442E-24 | 4.22126E-28 | -2.20328E-32 | 2.29331E-35 | -4.2905E-38 | -7.7267E-42 | 1.22267E-43 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 23.909 | mm | 0.0956 | printed | lens table of embodiments 1 to 3 in text.md |
| f_3 | focal length | position 3 | 22.636 | mm | 0.0905 | printed | lens table of embodiments 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiments 1, 2 and 3 are the same lens at 0, 4 and 8 dioptres. The short-sighted eye sees the
  picture at 250 mm and 125 mm. Traced from the eye, the light runs together towards that place
  behind the lens, so the object distances are negative, as printed.
- The focal length at 0 dioptres is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
