# Miniature camera lens, 7 elements, 12.9 mm, f/1.84

- lens: US12461431B2/example-500
- source: US12461431B2
- example: Example 500, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 1.84
- half_field_deg: 22.65
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12.9 mm at f/1.84, with a half field of 22.65
degrees.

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
- Half field: 22.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.636 | air |  |
| 2 | 4.384 | 1.93 | 1.58 / 60.7 | element 1, asphere |
| 3 | -15.53 | 0.036 | air | asphere |
| 4 | 7.937 | 0.414 | 1.61 / 25.6 | element 2, asphere |
| 5 | 3.064 | 0.312 | air | asphere |
| 6 | 64.934 | 1.275 | 1.53 / 55.7 | element 3, asphere |
| 7 | -162.497 | 0.036 | air | asphere |
| 8 | 3.452 | 0.314 | 1.61 / 25.6 | element 4, asphere |
| 9 | 2.713 | 0.304 | air | asphere |
| 10 | 12.419 | 0.904 | 1.67 / 19.2 | element 5, asphere |
| 11 | -92.203 | 1.165 | air | asphere |
| 12 | -3.374 | 0.315 | 1.61 / 25.6 | element 6, asphere |
| 13 | -3.93 | 0.535 | air | asphere |
| 14 | 9.697 | 0.689 | 1.54 / 55.9 | element 7, asphere |
| 15 | 6.592 | 4.21 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.530031468159E-04 | 4.547508015501E-04 | -2.112544088162E-04 | 7.245187790228E-05 | -1.941840494762E-05 | 3.938701317546E-06 | -5.877121239559E-07 | 6.393069095712E-08 | -5.025990819055E-09 | 2.78219752214E-10 | -1.022308245656E-11 | 2.211334166315E-13 | -2.103336818937E-15 |
| 3 | 0 | 5.928310428523E-03 | 6.06487180187E-04 | 1.868549266826E-04 | -2.902501188863E-04 | 1.126688175342E-04 | -2.435065707951E-05 | 3.364847039395E-06 | -3.10523985279E-07 | 1.928920447166E-08 | -7.936422217731E-10 | 2.067293479331E-11 | -3.080034405147E-13 | 1.996411825482E-15 |
| 4 | 0 | -2.143958843298E-02 | 7.119479106032E-03 | -1.576337966744E-03 | 1.504849792368E-04 | 2.769466533135E-05 | -1.316513739241E-05 | 2.466828169174E-06 | -2.791729301528E-07 | 2.050922096989E-08 | -9.812972379261E-10 | 2.943482004918E-11 | -5.014252513335E-13 | 3.69376431073E-15 |
| 5 | 0 | -3.06750912488E-02 | 1.229024006496E-02 | -5.560302522494E-03 | 2.240442746752E-03 | -9.240414695094E-04 | 3.81629526126E-04 | -1.29808409891E-04 | 3.198694290059E-05 | -5.454438963907E-06 | 6.262574612243E-07 | -4.624496087105E-08 | 1.985585071522E-09 | -3.771094830846E-11 |
| 6 | 0 | 1.403782421817E-02 | 3.869003538816E-03 | -3.948867164903E-03 | 1.727731481168E-03 | -4.401480640318E-04 | 6.979811479102E-05 | -7.083057125742E-06 | 4.675816876259E-07 | -2.024847288003E-08 | 5.704165152618E-10 | -1.006789350982E-11 | 1.011518672828E-13 | -4.416116364938E-16 |
| 7 | 0 | 1.173713151741E-02 | -8.902225186515E-03 | 6.860914613816E-03 | -4.701164643105E-03 | 2.461700174564E-03 | -9.349309353264E-04 | 2.546124644905E-04 | -4.936208042571E-05 | 6.713271073761E-06 | -6.222037040996E-07 | 3.721861118855E-08 | -1.288410562978E-09 | 1.951202238124E-11 |
| 8 | 0 | -9.3665394614E-03 | -2.753502736939E-02 | 2.033680658458E-02 | -1.019549891305E-02 | 3.66790016978E-03 | -9.25373694969E-04 | 1.625550812225E-04 | -1.982795511453E-05 | 1.662163184756E-06 | -9.340417246791E-08 | 3.346700831129E-09 | -6.888234936519E-11 | 6.184115498705E-13 |
| 9 | 0 | -8.429085058626E-03 | -2.364870911118E-02 | 1.640551685445E-02 | -5.719982586257E-03 | 1.010939955588E-03 | -6.824358213973E-05 | 1.271212228798E-05 | -1.193190958834E-05 | 4.170121867388E-06 | -7.579171563538E-07 | 7.810132967561E-08 | -4.297633207261E-09 | 9.647234178999E-11 |
| 10 | 0 | 1.072894927919E-02 | -9.566347049843E-03 | 1.372678591856E-02 | -1.217962595E-02 | 8.32631022513E-03 | -4.156197589887E-03 | 1.436096202284E-03 | -3.36634605241E-04 | 5.243082868765E-05 | -5.166149901838E-06 | 2.853437136778E-07 | -5.914274535804E-09 | -7.063955219624E-11 |
| 11 | 0 | -1.258559598556E-03 | 3.689720423139E-03 | -7.74974777149E-03 | 1.166098654511E-02 | -1.109019956155E-02 | 7.082562317084E-03 | -3.162385789602E-03 | 1.002613797636E-03 | -2.24944232304E-04 | 3.492468758435E-05 | -3.568679639771E-06 | 2.157990224674E-07 | -5.84759249155E-09 |
| 12 | 0 | 2.25871982144E-02 | 2.259586602096E-03 | -3.199044245227E-03 | 1.196580674591E-03 | -3.742751667752E-04 | 7.269102734602E-05 | -4.675516924268E-06 | -8.456114725588E-07 | 1.920161677251E-07 | -1.629262801208E-08 | 7.167579541415E-10 | -1.62771796849E-11 | 1.515065212214E-13 |
| 13 | 0 | 1.195449076217E-02 | 1.31585499927E-02 | -1.440066492649E-02 | 1.220906923371E-02 | -7.972962580026E-03 | 3.737041611889E-03 | -1.254657753689E-03 | 3.02707083201E-04 | -5.199419298726E-05 | 6.193794464476E-06 | -4.857498239311E-07 | 2.254254942042E-08 | -4.689171276978E-10 |
| 14 | 0 | -3.91167522372E-02 | 9.625414070906E-03 | 1.697518881988E-03 | -4.234584334446E-03 | 2.861383052825E-03 | -1.202832956131E-03 | 3.475197636883E-04 | -7.042652388371E-05 | 9.973086789447E-06 | -9.65009378749E-07 | 6.070623892127E-08 | -2.23372009101E-09 | 3.642244177832E-11 |
| 15 | 0 | -3.1541275153E-02 | 5.774804949111E-03 | -1.430131097701E-04 | -9.515486164081E-04 | 6.394212892277E-04 | -2.425652834918E-04 | 6.102174438354E-05 | -1.060351214754E-05 | 1.28080939609E-06 | -1.057570324045E-07 | 5.700781748113E-09 | -1.810326746503E-10 | 2.572618285558E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.194 | printed | lens table of Example 500 in text.md |
| f_e1 | focal length of element 1 |  | 6.055 | mm | 0.303 | printed | lens table of Example 500 in text.md |
| f_e2 | focal length of element 2 |  | -8.341 | mm | 0.417 | printed | lens table of Example 500 in text.md |
| f_e3 | focal length of element 3 |  | 86.638 | mm | 9.383 | printed | lens table of Example 500 in text.md |
| f_e4 | focal length of element 4 |  | -24.468 | mm | 1.223 | printed | lens table of Example 500 in text.md |
| f_e5 | focal length of element 5 |  | 16.224 | mm | 0.811 | printed | lens table of Example 500 in text.md |
| f_e6 | focal length of element 6 |  | -49.211 | mm | 3.027 | printed | lens table of Example 500 in text.md |
| f_e7 | focal length of element 7 |  | -40.917 | mm | 2.093 | printed | lens table of Example 500 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- The table was read by an AI from the text of the patent and traced before it was taken.
