# Miniature camera lens, 8 elements, 11.53 mm, f/1.675

- lens: US12566319B2/example-500
- source: US12566319B2
- example: Example 500, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.53
- f_number: 1.675
- half_field_deg: 41.862
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out wide-angle lenses for telephones.
It has 8 elements and 16 aspheric surfaces. The focal length is 11.53 mm at f/1.675, with a half
field of 41.862 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.862 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.792 | air |  |
| 2 | 4.44 | 0.447 | 1.67 / 19.2 | element 1, asphere |
| 3 | 3.88 | 0.081 | air | asphere |
| 4 | 4.059 | 1.012 | 1.54 / 55.9 | element 2, asphere |
| 5 | 3.614 | 0.153 | air | asphere |
| 6 | 3.881 | 1.545 | 1.54 / 55.9 | element 3, asphere |
| 7 | 19.631 | 0.16 | air | asphere |
| 8 | 7.897 | 0.441 | 1.67 / 19.2 | element 4, asphere |
| 9 | 7.158 | 1.286 | air | asphere |
| 10 | 118.726 | 0.949 | 1.59 / 28.3 | element 5, asphere |
| 11 | 26.823 | 0.625 | air | asphere |
| 12 | -7.609 | 0.986 | 1.57 / 37.4 | element 6, asphere |
| 13 | -6.213 | 0.058 | air | asphere |
| 14 | 5.608 | 1.362 | 1.54 / 55.9 | element 7, asphere |
| 15 | 30.92 | 0.652 | air | asphere |
| 16 | -8.303 | 0.464 | 1.53 / 55.7 | element 8, asphere |
| 17 | 11.243 | 2.841 | air | asphere |
| 18 | infinity | 0.157 | 1.52 / 64.2 | filter |
| 19 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.342294902778E-03 | -2.33879364463E-03 | 4.807368069546E-04 | -7.197715492636E-05 | 6.066853130722E-06 | -2.603113583819E-07 | 4.453487946542E-09 | 0 |
| 3 | 0 | 7.816095796435E-03 | -4.34930824666E-03 | 7.834983431076E-04 | -1.013470875167E-04 | 7.928252667638E-06 | -3.268399334667E-07 | 5.249805756065E-09 | 0 |
| 4 | 0 | 5.803142180741E-05 | -9.012598576861E-04 | -4.243537969768E-05 | 4.402920403044E-05 | -6.38997406538E-06 | 3.978731522912E-07 | -9.60943179332E-09 | 0 |
| 5 | 0 | -1.829669817696E-02 | 4.032339245753E-03 | -1.091221333137E-03 | 1.995273495494E-04 | -2.140580584227E-05 | 1.200018408956E-06 | -2.803398446479E-08 | 0 |
| 6 | 0 | -1.068394286335E-02 | 2.735125455799E-03 | -6.889709171569E-04 | 1.241217119112E-04 | -1.364473699552E-05 | 8.231831625142E-07 | -2.124504423614E-08 | 0 |
| 7 | 0 | -1.072442273552E-02 | 3.521606597683E-03 | -6.223487879765E-04 | 6.672873820903E-05 | -2.768505732193E-06 | -6.914204687779E-08 | 6.706564644204E-09 | 0 |
| 8 | 0 | -1.6695404648E-02 | 3.867187206295E-03 | -5.665304402434E-04 | 4.003808725926E-05 | 7.944705516044E-07 | -3.403115051312E-07 | 1.647487644816E-08 | 0 |
| 9 | 0 | -7.036244770124E-03 | 1.18692932744E-03 | 5.33611623756E-05 | -5.392045442568E-05 | 1.020576684929E-05 | -8.910647724247E-07 | 3.150207610775E-08 | 0 |
| 10 | 0 | -5.356941902273E-03 | -2.660105604046E-04 | 1.505586507306E-05 | 2.238925459515E-05 | -6.195620491809E-06 | 6.457520341958E-07 | -2.486801005482E-08 | 0 |
| 11 | 0 | -1.708414369221E-03 | -5.151620196873E-04 | -2.359084659581E-05 | 1.943692040306E-05 | -3.116303805009E-06 | 2.069703333158E-07 | -4.862702475685E-09 | 0 |
| 12 | 0 | 1.52413971801E-02 | -2.748601032123E-03 | 2.63705426827E-04 | -1.14854143959E-05 | -4.05359822589E-07 | 5.305433913827E-08 | -1.236907289705E-09 | 0 |
| 13 | 0 | -1.10115425721E-03 | -3.938803753556E-04 | 8.280932455863E-05 | -5.884284373557E-06 | 2.277682007687E-07 | -4.671444471011E-09 | 3.462400738483E-11 | 0 |
| 14 | 0 | -1.118965158278E-02 | -7.985196405402E-05 | -3.185156972037E-05 | 6.571358580271E-06 | -3.600350286621E-07 | 8.447328133505E-09 | -7.594309210342E-11 | 1.446723843048E-21 |
| 15 | 0 | 5.29125356891E-03 | -1.78198447377E-03 | 1.650459313848E-04 | -8.281416626008E-06 | 2.417947292604E-07 | -3.890265804551E-09 | 2.683854150018E-11 | -1.790264265247E-21 |
| 16 | 0 | -4.435089891443E-03 | 7.637380698733E-04 | -5.154546779306E-05 | 1.949436049865E-06 | -4.357407372513E-08 | 5.751150508047E-10 | -4.170969479248E-12 | 1.295321737382E-14 |
| 17 | 0 | -9.375853037719E-03 | 9.754066790657E-04 | -6.517683474466E-05 | 2.703120627624E-06 | -7.082058782767E-08 | 1.13700626608E-09 | -1.014502474739E-11 | 3.83419564035E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.53 | mm | 0.173 | printed | lens table of Example 500 in text.md |
| f_e1 | focal length of element 1 |  | -67.132 | mm | 5.633 | printed | lens table of Example 500 in text.md |
| f_e2 | focal length of element 2 |  | -305.423 | mm | 116.604 | printed | lens table of Example 500 in text.md |
| f_e3 | focal length of element 3 |  | 8.562 | mm | 0.428 | printed | lens table of Example 500 in text.md |
| f_e4 | focal length of element 4 |  | -148.887 | mm | 27.709 | printed | lens table of Example 500 in text.md |
| f_e5 | focal length of element 5 |  | -58.862 | mm | 4.331 | printed | lens table of Example 500 in text.md |
| f_e6 | focal length of element 6 |  | 47.407 | mm | 2.809 | printed | lens table of Example 500 in text.md |
| f_e7 | focal length of element 7 |  | 12.31 | mm | 0.616 | printed | lens table of Example 500 in text.md |
| f_e8 | focal length of element 8 |  | -8.827 | mm | 0.441 | printed | lens table of Example 500 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
