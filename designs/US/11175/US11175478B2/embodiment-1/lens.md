# Miniature camera lens, 4 elements, 2.84 mm, f/1.34

- lens: US11175478B2/embodiment-1
- source: US11175478B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: 1.34
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.84 mm at f/1.34.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.2265 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.36.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8202 | 0.5027 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.258 | 0.0652 | air | asphere |
| 3 | 0.7703 | 0.3 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.4097 | 0.7377 | air | asphere |
| 5 | 4.5553 | 0.3854 | 1.53 / 55.8 | element 3, asphere |
| 6 | 1.1328 | 0.203 | air | asphere |
| 7 | 0.6865 | 0.783 | 1.53 / 55.8 | element 4, asphere |
| 8 | 1.6207 | 0.4289 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 | |
| 10 | infinity | 0.3749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.1127 | 2.4716E-02 | 1.4688E-01 | -4.0340E-01 | 6.5619E-01 | -6.5254E-01 | 3.5834E-01 | -8.4156E-02 |
| 2 | -11.8588 | -2.0396E-01 | 4.4580E-01 | -6.9799E-01 | 6.3247E-01 | -2.9404E-01 | 5.1644E-02 | -1.3137E-03 |
| 3 | -2.5649 | -2.3513E-01 | 1.1028E+00 | -2.5894E+00 | 2.9545E+00 | -1.8175E+00 | 6.0456E-01 | -8.8824E-02 |
| 4 | -3.1628 | 3.6434E-01 | -5.1474E-01 | 4.0162E-01 | -7.1192E-01 | 1.0568E+00 | -6.9864E-01 | 1.7158E-01 |
| 5 | -99.0000 | -4.2141E-01 | 1.6411E+00 | -3.8440E+00 | 5.1901E+00 | -4.1578E+00 | 1.8028E+00 | -3.2695E-01 |
| 6 | -23.0135 | -9.1307E-01 | 2.3379E+00 | -4.3716E+00 | 5.0748E+00 | -3.5032E+00 | 1.3000E+00 | -1.9670E-01 |
| 7 | -5.7441 | 6.5101E-03 | -1.9361E-01 | 5.0134E-02 | 4.9351E-02 | -3.1481E-02 | 6.7772E-03 | -5.1855E-04 |
| 8 | -4.6515 | 5.6084E-02 | -2.2830E-01 | 1.6651E-01 | -7.1228E-02 | 1.9163E-02 | -2.9536E-03 | 1.9437E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -10.02 | mm | 0.0802 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.78 | mm | 0.0222 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -2.98 | mm | 0.0238 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.76 | mm | 0.0141 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81802),
  `f_element2` (calculated 2.75635), `f_element4` (calculated 1.7415). The patent means something
  else, or the number was misread.
- A10 of surface 7 stands in the text as "4.935 IE-02^", read as 4.9351E-02.
