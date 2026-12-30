# Miniature camera lens, 7 elements, 2.04 mm

- lens: US11940600B2/example-10
- source: US11940600B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.2921 | 0.2979 | 1.54 / 55.9 | element 1, asphere |
| 2 | 20.7641 | 0.2857 | air | asphere |
| 3 | 1.9726 | 0.3823 | 1.64 / 23.5 | element 2, asphere |
| 4 | 5.1274 | 0.1206 | air | asphere |
| 5 | infinity | 0.0287 | air | stop in the patent, stop |
| 6 | -8230.555 | 0.54 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.7797 | 0.0244 | air | 6 in the patent, asphere |
| 8 | -6.7354 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 3.8366 | 0.024 | air | 8 in the patent, asphere |
| 10 | 5.0884 | 0.4685 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -4.6235 | 0.0631 | air | 10 in the patent, asphere |
| 12 | -4.9334 | 0.6518 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.4111 | 0.2778 | air | 12 in the patent, asphere |
| 14 | 1.044 | 0.4581 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6598 | 0.5044 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4823 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -30.9127 | 3.6716E-01 | -4.6682E-01 | 4.7599E-01 | -3.5434E-01 | 1.6915E-01 | -4.6054E-02 | 5.4028E-03 |
| 2 | -40.7711 | 8.6839E-01 | -1.2017E+00 | 1.4201E+00 | -3.2149E-01 | -2.2809E+00 | 2.6798E+00 | -8.8043E-01 |
| 3 | 1.9208 | 1.2628E-01 | -4.4996E-01 | 1.1014E+00 | -1.8227E+00 | 5.3925E-01 | 1.1073E+00 | -5.3478E-03 |
| 4 | -23.7675 | 1.4471E-01 | -2.305E-01 | 2.8554E+00 | -1.7641E+01 | 7.0352E+01 | -1.5311E+02 | 1.5897E+02 |
| 6 | 99 | 4.598E-02 | -1.6453E+00 | 2.9076E+01 | -3.2768E+02 | 2.1977E+03 | -8.9031E+03 | 2.0849E+04 |
| 7 | 4.5724 | -7.9716E-01 | 6.2847E+00 | -4.566E+01 | 1.8775E+02 | -4.0618E+02 | 2.077E+02 | 1.0237E+03 |
| 8 | -2.9444 | -1.2168E+00 | 8.1806E+00 | -6.1888E+01 | 2.9869E+02 | -9.3717E+02 | 1.8813E+03 | -2.2399E+03 |
| 9 | -46.2861 | -6.7988E-01 | 3.4795E+00 | -1.5608E+01 | 4.2545E+01 | -6.3648E+01 | 3.6542E+01 | 2.8803E+01 |
| 10 | -31.3464 | -3.0136E-01 | 2.3655E+00 | -1.1694E+01 | 3.6232E+01 | -7.1636E+01 | 9.0808E+01 | -7.1472E+01 |
| 11 | 7.335 | 8.0031E-02 | -1.0598E-01 | -3.3405E-01 | 1.9037E+00 | -4.3289E+00 | 5.197E+00 | -3.2518E+00 |
| 12 | -3.4804 | -2.5505E-02 | 1.6409E-01 | -1.033E+00 | 3.6625E+00 | -7.3048E+00 | 8.6366E+00 | -5.9459E+00 |
| 13 | -0.2267 | -3.4458E-01 | 1.5863E+00 | -4.0549E+00 | 7.3254E+00 | -8.7499E+00 | 6.8313E+00 | -3.3361E+00 |
| 14 | -8.0098 | -2.5593E-01 | 1.706E-01 | -4.3445E-02 | -1.1171E-01 | 1.7393E-01 | -1.2755E-01 | 5.1926E-02 |
| 15 | -3.1702 | -1.7831E-01 | 1.5969E-01 | -1.0928E-01 | 5.2979E-02 | -1.7781E-02 | 3.9941E-03 | -5.697E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -2.5198E+04 | 1.1292E+04 |
| 7 | -2.2255E+03 | 1.4123E+03 |
| 8 | 1.337E+03 | -2.4635E+02 |
| 9 | -5.4148E+01 | 2.2933E+01 |
| 10 | 3.18E+01 | -6.1048E+00 |
| 11 | 8.8171E-01 | -3.7046E-02 |
| 12 | 2.1747E+00 | -3.2277E-01 |
| 13 | 9.179E-01 | -1.0804E-01 |
| 14 | -1.0981E-02 | 9.3287E-04 |
| 15 | 4.6474E-05 | -1.6478E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.04 | mm | 0.00816 | printed | lens table of Example 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.83 | mm | 0.0306 | printed | lens table of Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 4.75 | mm | 0.038 | printed | lens table of Example 10 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.26 | mm | 0.0261 | printed | lens table of Example 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -3.63 | mm | 0.029 | printed | lens table of Example 10 in text.md |
| f_element5 | focal length of element 5 in air |  | 4.51 | mm | 0.0361 | printed | lens table of Example 10 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.4 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.72 | mm | 0.0458 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.02662). The
  patent means something else, or the number was misread.
